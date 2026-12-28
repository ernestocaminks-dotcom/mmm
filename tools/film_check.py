"""python3 tools/film_check.py "<episode>": checks the real video file, so it only works where the file is.

GitHub never has the film: the repository is public and the film is not published yet. There, only the
fingerprint written in the publishing note is compared with the review. This program opens the file itself."""
import json, pathlib, re, subprocess, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vault_check import frontmatter

LOUDNESS, PEAK = (-16, -13), -1.0


def film_faults(film):
    """Decodes every frame and every sound sample. An empty list means the file is sound."""
    out = []
    d = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,codec_name,width,height,r_frame_rate,duration",
                                   "-of", "json", str(film)], capture_output=True, text=True).stdout or "{}")
    streams = {s["codec_type"]: s for s in d.get("streams", [])}
    v, a = streams.get("video"), streams.get("audio")
    if not v or not a:
        return ["the file has no picture or no sound"]
    if (v["width"], v["height"], v["codec_name"], a["codec_name"]) != (1080, 1920, "h264", "aac"):
        out.append(f"it is {v['width']}x{v['height']} {v['codec_name']}/{a['codec_name']}, not 1080x1920 h264/aac")
    if abs(float(v["duration"]) - float(a["duration"])) > .15:
        out.append(f"picture lasts {v['duration']} s and sound {a['duration']} s")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-xerror", "-i", str(film), "-vf", "scale=270:-2,blackdetect=d=0.3,freezedetect=d=2",
                        "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"], capture_output=True, text=True)
    if r.returncode:
        out.append("it cannot be decoded to the end: " + r.stderr.strip().splitlines()[-1])
        return out
    out += [f"black picture at {t} s" for t in re.findall(r"black_start:([\d.]+)", r.stderr)]
    out += [f"frozen picture at {t} s" for t in re.findall(r"freeze_start: ([\d.]+)", r.stderr)]
    loud, peak = float(re.findall(r"I:\s+(-?[\d.]+|-inf) LUFS", r.stderr)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", r.stderr)[-1])
    if not LOUDNESS[0] <= loud <= LOUDNESS[1]:
        out.append(f"loudness {loud} LUFS")
    if peak > PEAK:
        out.append(f"peak {peak} dBFS")
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    from post_package import EPISODES, sha
    pub = frontmatter((EPISODES / sys.argv[1] / f"{sys.argv[1]} Publishing.md").read_text(encoding="utf8"))
    film = pathlib.Path(str(pub.get("final_file") or ""))
    if not film.is_file():
        sys.exit(f"NOT CHECKED: the film is not on this machine ({film})")
    faults = film_faults(film)
    if sha(film.read_bytes()) != pub.get("final_sha"):
        faults.append("it is not the film whose fingerprint is in the publishing note")
    print(f"{film.name}, {film.stat().st_size:,} bytes, {sha(film.read_bytes())}")
    sys.exit("\n".join("- " + f for f in faults) if faults else print("the real file was decoded to the end: no faults"))
