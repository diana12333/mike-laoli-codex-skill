#!/usr/bin/env python3
"""Authorized YouTube audio/video ASR pipeline for building distilled notes.

This script intentionally requires an explicit rights flag. It can create full
local transcripts, but the skill should only store distilled notes/frameworks.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path


def load_targets(args: argparse.Namespace) -> list[dict]:
    targets: list[dict] = []
    if args.channel_json:
        data = json.loads(Path(args.channel_json).read_text(encoding="utf-8"))
        for index, entry in enumerate(data.get("entries") or [], start=1):
            targets.append(
                {
                    "index": index,
                    "id": entry["id"],
                    "title": entry.get("title") or entry["id"],
                    "url": entry.get("url") or f"https://www.youtube.com/watch?v={entry['id']}",
                }
            )
    for url in args.url or []:
        video_id = url.rsplit("v=", 1)[-1].split("&", 1)[0] if "v=" in url else url.rsplit("/", 1)[-1]
        targets.append({"index": None, "id": video_id, "title": video_id, "url": url})

    if args.start_index:
        targets = [t for t in targets if t.get("index") and t["index"] >= args.start_index]
    if args.limit:
        targets = targets[: args.limit]
    return targets


def run_yt_dlp(target: dict, out_dir: Path, args: argparse.Namespace) -> Path:
    media_dir = out_dir / "media"
    media_dir.mkdir(parents=True, exist_ok=True)
    existing = sorted(media_dir.glob(f"{target['id']}.*"))
    if args.skip_existing and existing:
        print("SKIP_MEDIA", target["id"], existing[-1], flush=True)
        return existing[-1]

    template = str(media_dir / "%(id)s.%(ext)s")

    cmd = [
        sys.executable,
        "-m",
        "yt_dlp",
        "--extractor-args",
        ";".join(filter(None, [f"youtube:player_client={args.player_client}", args.extractor_args])),
        "-f",
        args.format,
        "--no-playlist",
        "-o",
        template,
    ]
    if args.cookies_from_browser:
        cmd.extend(["--cookies-from-browser", args.cookies_from_browser])
    if args.cookies:
        cmd.extend(["--cookies", args.cookies])
    cmd.append(target["url"])
    print("DOWNLOAD", target["id"], target["title"], flush=True)
    subprocess.run(cmd, check=True)

    matches = sorted(media_dir.glob(f"{target['id']}.*"))
    if not matches:
        raise FileNotFoundError(f"yt-dlp completed but no media file found for {target['id']}")
    return matches[-1]


def transcribe(media: Path, target: dict, out_dir: Path, args: argparse.Namespace, model=None) -> Path:
    try:
        from faster_whisper import WhisperModel
    except Exception as exc:  # pragma: no cover - environment guard
        raise SystemExit("Install faster-whisper in the active Python environment first.") from exc

    transcript_dir = out_dir / "transcripts"
    transcript_dir.mkdir(parents=True, exist_ok=True)
    json_out = transcript_dir / f"{target['id']}.asr.json"
    txt_out = transcript_dir / f"{target['id']}.asr.txt"
    if args.skip_existing and json_out.exists() and txt_out.exists():
        print("SKIP_TRANSCRIPT", target["id"], flush=True)
        return json_out

    if model is None:
        print("LOAD_MODEL", args.model, flush=True)
        model = WhisperModel(args.model, device=args.device, compute_type=args.compute_type)
    print("TRANSCRIBE", media, flush=True)
    language = None if args.language in {"", "auto", "none", "None"} else args.language
    segments, info = model.transcribe(
        str(media),
        language=language,
        beam_size=args.beam_size,
        vad_filter=True,
    )

    rows = []
    for segment in segments:
        text = segment.text.strip()
        if text:
            rows.append({"start": segment.start, "end": segment.end, "text": text})

    full_text = "\n".join(row["text"] for row in rows)
    payload = {
        "video_id": target["id"],
        "title": target.get("title"),
        "url": target.get("url"),
        "language": info.language,
        "duration": info.duration,
        "segments": rows,
        "text": full_text,
    }
    json_out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    txt_out.write_text(full_text, encoding="utf-8")
    print("WROTE", json_out, "chars", len(full_text), "segments", len(rows), flush=True)
    return json_out


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Download authorized YouTube media and transcribe with faster-whisper.")
    parser.add_argument("--i-have-rights", action="store_true", help="Confirm you have rights/authorization to download and transcribe these videos.")
    parser.add_argument("--channel-json", help="yt-dlp flat playlist JSON, e.g. /tmp/mikelaoli/channel.json")
    parser.add_argument("--url", action="append", help="Video URL. Can be supplied multiple times.")
    parser.add_argument("--out-dir", default="/tmp/mikelaoli/asr", help="Output directory for media and transcripts.")
    parser.add_argument("--start-index", type=int, help="Start from this 1-based channel index.")
    parser.add_argument("--limit", type=int, help="Limit number of videos.")
    parser.add_argument("--skip-existing", action="store_true", default=True)
    parser.add_argument("--download-only", action="store_true")
    parser.add_argument("--transcribe-only", action="store_true")
    parser.add_argument("--media-file", help="Use this media file with --url/--transcribe-only for a single target.")
    parser.add_argument("--player-client", default="android")
    parser.add_argument("--extractor-args", default="", help="Extra yt-dlp YouTube extractor args after player_client, separated by semicolons.")
    parser.add_argument("--cookies-from-browser", help="Optional yt-dlp browser cookie source, e.g. chrome or chrome:Default. Use only with authorization.")
    parser.add_argument("--cookies", help="Optional Netscape cookie file for yt-dlp. Use only with authorization.")
    parser.add_argument("--format", default="18/best")
    parser.add_argument("--model", default="small")
    parser.add_argument("--language", default="zh", help="Whisper language code, or auto to let Whisper detect the language.")
    parser.add_argument("--device", default="cpu")
    parser.add_argument("--compute-type", default="int8")
    parser.add_argument("--beam-size", type=int, default=5)
    parser.add_argument("--status-json", help="Write per-video success/failure status JSON.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not args.i_have_rights:
        raise SystemExit("Refusing to run: pass --i-have-rights after confirming authorization.")
    if not args.channel_json and not args.url:
        raise SystemExit("Provide --channel-json or at least one --url.")

    os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    targets = load_targets(args)
    if not targets:
        print("No targets selected.")
        return 0

    model = None
    if not args.download_only:
        from faster_whisper import WhisperModel

        print("LOAD_MODEL", args.model, flush=True)
        model = WhisperModel(args.model, device=args.device, compute_type=args.compute_type)

    statuses = []
    for target in targets:
        status = {"id": target["id"], "index": target.get("index"), "title": target.get("title"), "url": target.get("url")}
        try:
            media = Path(args.media_file) if args.media_file else None
            if not args.transcribe_only:
                media = run_yt_dlp(target, out_dir, args)
                status["media"] = str(media)
            if not args.download_only:
                if media is None:
                    raise RuntimeError("--transcribe-only requires --media-file")
                transcript = transcribe(media, target, out_dir, args, model=model)
                status["transcript"] = str(transcript)
            status["status"] = "ok"
        except Exception as exc:
            status["status"] = "error"
            status["error_type"] = type(exc).__name__
            status["error"] = str(exc)
            print("ERROR", target["id"], type(exc).__name__, str(exc), flush=True)
        statuses.append(status)

    if args.status_json:
        status_path = Path(args.status_json)
        status_path.parent.mkdir(parents=True, exist_ok=True)
        status_path.write_text(json.dumps(statuses, ensure_ascii=False, indent=2), encoding="utf-8")
        print("STATUS", status_path, flush=True)

    if any(s["status"] != "ok" for s in statuses):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
