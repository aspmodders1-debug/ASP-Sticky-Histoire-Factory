#!/usr/bin/env python3
"""LosslessCut ka headless badlaav: ffmpeg stream-copy trim, zero re-encode.
Usage: python tools/lossless_trim.py in.mp4 out.mp4 START_SEC DURATION_SEC"""
import subprocess, sys

def main():
    src, dst, start, dur = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", start, "-i", src,
                    "-t", dur, "-c", "copy", dst], check=True)
    print("OK", dst)

if __name__ == "__main__":
    main()
