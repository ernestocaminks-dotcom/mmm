"""Has an audio model listen to a film. Free, runs on our own machine, sends the film nowhere.

python3 tools/listen.py <film> <server> [--control <older film with a known fault>] [--at <from> <to> ...]

Two listeners, because each misses things. Start one at a time with llama.cpp (the source is inside the
llama-cpp-python package on PyPI, vendor/llama.cpp; build the target llama-server; models from huggingface.co/ggml-org):
  Voxtral-Mini-3B-2507 (Q4, 3 GB)            llama-server -m MODEL --mmproj MMPROJ --port 8099 -c 4096 -np 1
  Qwen3-Omni-30B-A3B-Instruct (Q4, 20 GB)    the same, plus --no-repack --no-warmup, needs 15 GB of memory

Also play a word in doubt as a clip of under a second: with the sentence around it, Qwen guesses the word.
Each clip is asked about without telling the model what it should hear. The last clip is also played with the end
cut off. A listener that does not notice the cut, or the fault in the control film, is not to be believed.
What they cannot do (tested 2026-12-28 on Nagata 3): they miss holes of a quarter of a second in the voice, they may
"correct" a word from its context, and they do not judge taste. They do not replace a person's ears.
"""
import argparse, base64, json, subprocess, tempfile, urllib.request

ASK = "Transcribe the speech word for word, then in one short sentence describe the other sounds and whether they cover any words."
WHOLE = ("Listen to the whole recording. In up to 6 short points: how the narrator sounds, how music and other sounds sit against "
         "the voice, how it ends, and anything that sounds wrong, with its time.")


def call(server, path, body):
    r = urllib.request.Request(server + path, json.dumps(body).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=600))


def clip(film, start, end):
    with tempfile.NamedTemporaryFile(suffix=".wav") as t:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(end - start), "-i", film,
                        "-vn", "-ac", "1", "-ar", "16000", t.name], check=True)
        return base64.b64encode(t.read()).decode()


def hear(server, model, wav, question, n):
    if "voxtral" in model.lower():   # it answers questions badly at this size, but writes down what it hears
        marker = json.load(urllib.request.urlopen(server + "/props")).get("media_marker", "<__media__>")
        return call(server, "/completion", {"temperature": 0, "n_predict": n, "prompt": {
            "prompt_string": f"[INST]{marker}[/INST]lang:en[TRANSCRIBE]", "multimodal_data": [wav]}})["content"].strip()
    return call(server, "/v1/chat/completions", {"temperature": 0, "max_tokens": n, "messages": [{"role": "user", "content": [
        {"type": "input_audio", "input_audio": {"data": wav, "format": "wav"}}, {"type": "text", "text": question}]}]})["choices"][0]["message"]["content"].strip()


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("film")
    p.add_argument("server")
    p.add_argument("--control")
    p.add_argument("--at", nargs="*", type=float, default=[])
    a = p.parse_args()
    model = json.load(urllib.request.urlopen(a.server + "/v1/models"))["data"][0]["id"]
    length = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.film],
                                  capture_output=True, text=True, check=True).stdout)
    print("listener:", model, flush=True)
    spans = list(zip(a.at[::2], a.at[1::2])) or [(0, length)]
    for s, e in spans:
        print(f"{s:.1f}-{e:.1f} film    | {hear(a.server, model, clip(a.film, s, e), ASK, 120)!r}", flush=True)
        if a.control:
            print(f"{s:.1f}-{e:.1f} control | {hear(a.server, model, clip(a.control, s, e), ASK, 120)!r}", flush=True)
    s, e = spans[-1]
    print(f"last clip, end cut off | {hear(a.server, model, clip(a.film, s, e - .85), ASK, 120)!r}", flush=True)
    if "voxtral" not in model.lower():
        print("whole film |", hear(a.server, model, clip(a.film, 0, length), WHOLE, 300))
