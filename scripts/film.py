"""Prepare the 30s six-scene edit offline, or inspect a delivered master."""
import argparse
import html
import json
from pathlib import Path
import shutil
import subprocess

ASSETS = Path(__file__).resolve().parent.parent / "assets"
LABELS = ["青花", "大漆", "竹影", "敦煌", "烟雨", "玉韵"]


def ff(*args, capture=False):
    return subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-n",
                           "-v", "info" if capture else "error", *map(str, args)],
                          check=True, capture_output=capture)


def probe(path, count=False):
    if not path.is_file():
        raise SystemExit("找不到文件 " + str(path))
    cmd = ["ffprobe", "-v", "error", "-of", "json", "-show_streams", "-show_format"]
    if count:
        cmd.append("-count_frames")
    return json.loads(subprocess.check_output(cmd + [str(path.resolve())]))


def stream(info, kind):
    for item in info["streams"]:
        if item["codec_type"] == kind:
            return item
    raise SystemExit("缺少轨道 " + kind)


def duration(info, kind):
    s = stream(info, kind)
    return float(s.get("duration", info["format"].get("duration", 0)))


def encode(dest, *args):
    ff(*args, "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset",
       "veryfast", "-crf", "14", "-g", "24", dest)


def titles(args):
    def check(s, n):
        if len(s) != n or any(c.isspace() or not c.isprintable() for c in s):
            raise SystemExit("请使用四字片名和六个两字小题，其他文字长度请另排版")
        return html.escape(s)
    title = check(args.title, 4)
    page = (ASSETS / "six.html").read_text(encoding="utf-8")
    page = page.replace("东方雅物 · 六境 | 逐水", title).replace('aria-label="东方雅物"', 'aria-label="'+title+'"')
    tags = lambda s: "".join("<span>"+html.escape(c)+"</span>" for c in s)
    page = page.replace(tags("东方雅物"), tags(args.title))
    for i, (old, new) in enumerate(zip(LABELS, args.names)):
        check(new, 2)
        row = next(line for line in page.splitlines() if 'id="poem%d"' % i in line)
        pair = lambda s: "".join("<b>"+html.escape(c)+"</b>" for c in s)
        page = page.replace(row, row.replace(pair(old), pair(new)))
    return page.replace("WeibeiSC-Bold.otf", "display"+args.font.suffix.lower())


def prepare(args):
    if not args.media_only and not (args.font and args.gsap):
        raise SystemExit("完整工程需 --font 和 --gsap，纯素材粗剪可用 --media-only")
    page = None if args.media_only else titles(args)
    if page and args.font.suffix.lower() not in [".ttf", ".otf", ".woff2"]:
        raise SystemExit("请提供有授权的 TTF、OTF 或 WOFF2 字体")
    for src in ([args.font, args.gsap] if page else []):
        if not src.is_file():
            raise SystemExit("缺少本地文件 " + str(src))
    if duration(probe(args.mix), "audio") < 29.98:
        raise SystemExit("音轨不足 30 秒，请先完成混音")
    for src in args.clips:
        info = probe(src)
        v = stream(info, "video")
        if abs(v["width"]/v["height"] - 16/9) > .05 or duration(info, "video") < 4.98:
            raise SystemExit("需要已校正方向、接近 16:9 且满 5 秒的镜头 " + str(src))
    root = args.output.resolve()
    root.mkdir(parents=True, exist_ok=False)
    a = root / "assets"
    a.mkdir()
    if page:
        shutil.copyfile(args.font, a / ("display"+args.font.suffix.lower()))
        shutil.copyfile(args.gsap, a / "gsap.min.js")
    ff("-i", args.mix.resolve(), "-map", "0:a:0", "-t", "30", "-ar", "48000",
       "-ac", "2", "-c:a", "pcm_s16le", a/"score.wav")
    for i, src in enumerate(args.clips, 1):
        dst = a/("%02d.mp4" % i)
        encode(dst, "-i", src.resolve(), "-map", "0:v:0", "-vf",
               "setpts=PTS-STARTPTS,fps=24,scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1",
               "-frames:v", "120")
        if int(stream(probe(dst, True), "video")["nb_read_frames"]) != 120:
            raise SystemExit("源镜头解码后不满 120 帧 " + str(src))
    # 208 frames. The outgoing and incoming shots share a 16-frame pan.
    pan = (
        "[0:v]tpad=stop_mode=clone:stop=88[a];"
        "[1:v]trim=end_frame=104,tpad=start_mode=clone:start=104[b];"
        "[a][b]hstack,crop=1280:720:'1280*if(lt(n,112),0.5*pow(clip((n-104)/8,0,1),3),"
        "1-0.5*pow(clip((120-n)/8,0,1),3))':0,split[orig][blur];"
        "[blur]gblur=sigma=58:sigmaV=0.1:steps=3[soft];"
        "[orig][soft]blend=all_expr='A+(B-A)*pow(max(0,1-abs(N-113)/7),1.3)'[v]")
    encode(a/"pan.mp4", "-i", a/"02.mp4", "-i", a/"03.mp4", "-filter_complex", pan, "-map", "[v]")
    # Pull moving details from opposite sides of the frame for the title.
    bridge = (
        "[0:v]trim=start_frame=55:end_frame=76,setpts=4*(PTS-STARTPTS),crop=480:270:20:148,"
        "framerate=fps=24:interp_start=0:interp_end=255:scene=100,trim=end_frame=64,"
        "scale=1280:720,gblur=sigma=10:sigmaV=3,eq=saturation=0.34:brightness=-0.19:contrast=1.15[ink];"
        "[1:v]trim=start_frame=63:end_frame=84,setpts=4*(PTS-STARTPTS),crop=544:306:590:303,"
        "framerate=fps=24:interp_start=0:interp_end=255:scene=100,trim=end_frame=64,"
        "scale=1280:720,gblur=sigma=7:sigmaV=2.8,eq=saturation=1.1:brightness=-0.06[gold];"
        "[ink][gold]blend=all_expr='A+(B-A)*clip((T-0.42-0.86*X/W+0.35*Y/H)/0.86,0,1)',"
        "vignette=PI/4.3,setsar=1,settb=1/24000,setpts=9/8*PTS,"
        "framerate=fps=24:interp_start=0:interp_end=255:scene=100,tpad=stop_mode=clone:stop=2[v]")
    encode(a/"bridge.mp4", "-i", a/"03.mp4", "-i", a/"04.mp4",
           "-filter_complex", bridge, "-map", "[v]", "-frames:v", "72")
    for name, n in [("bridge",72),("pan",208)]:
        if int(stream(probe(a/(name+".mp4"), True),"video")["nb_read_frames"]) != n:
            raise SystemExit("转场长度异常 " + name)
    if args.media_only:
        inputs = []
        for item in ("01.mp4","pan.mp4","bridge.mp4","04.mp4","05.mp4","06.mp4","score.wav"):
            inputs.extend(["-i",a/item])
        cuts = "[0:v]trim=end_frame=112,setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[2:v]trim=start_frame=8,setpts=PTS-STARTPTS[c];[3:v]trim=end_frame=112,setpts=PTS-STARTPTS[d];[4:v]trim=end_frame=112,setpts=PTS-STARTPTS[e];[5:v]trim=end_frame=112,setpts=PTS-STARTPTS[f];[a][b][c][d][e][f]concat=n=6:v=1:a=0,fade=t=out:s=704:n=15[v]"
        ff(*inputs, "-filter_complex", cuts, "-map","[v]","-map","6:a:0",
           "-c:v","libx264","-pix_fmt","yuv420p","-r","24","-c:a","aac",
           "-ar","48000","-ac","2","-t","30","-movflags","+faststart",root/"rough.mp4")
        print("无字粗剪已生成，缺片名和动态排版",root/"rough.mp4")
        return
    (root/"index.html").write_text(page, encoding="utf-8")
    print("工程已生成，需检查构图、字体和转场后再渲染", root)


def verify(args):
    movie = args.movie.resolve()
    info = probe(movie, True)
    v, a = stream(info, "video"), stream(info, "audio")
    report = dict(width=v["width"],height=v["height"],fps=v["avg_frame_rate"],
                  frames=int(v["nb_read_frames"]),video_seconds=duration(info,"video"),
                  audio_seconds=duration(info,"audio"),audio_hz=a["sample_rate"],
                  channels=a["channels"],video=v["codec_name"],audio=a["codec_name"])
    out = args.output.resolve()
    out.mkdir(parents=True,exist_ok=False)
    result = ff("-xerror","-i",movie,"-vf","blackdetect=d=0.1,freezedetect=d=0.35:n=-50dB",
                "-af","ebur128=peak=true","-f","null","-",capture=True)
    log = result.stderr.decode("utf-8","replace")
    (out/"decode.log").write_text(log, encoding="utf-8")
    print(log.split("Summary:")[-1][-500:])
    (out/"report.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(report)
    if not (v["width"] == 1280 and v["height"] == 720 and report["frames"] == 720 and
            report["fps"] == "24/1" and abs(report["video_seconds"]-30)<.01 and
            abs(report["audio_seconds"]-30)<.05 and a["sample_rate"]=="48000" and
            a["channels"]==2 and report["video"]=="h264" and report["audio"]=="aac"):
        raise SystemExit("规格不符，请检查 report.json")
    marks = [112,224,316,384,496,608]
    select = "+".join("eq(n\\,%d)" % (m+i) for m in marks for i in [-6,-3,-1,0,2,5])
    for name, vf in [("cuts","select="+select+",scale=256:144,tile=6x6"),
                     ("story","fps=1,scale=288:162,tile=5x6")]:
        ff("-i",movie,"-vf",vf,"-q:v","2","-frames:v","1",out/(name+".jpg"))
    print("技术规格通过，仍需看片、听音、检查黑帧和停帧日志。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    cmd = parser.add_subparsers(dest="action",required=True)
    p = cmd.add_parser("prepare")
    p.add_argument("--clips",nargs=6,type=Path,required=True)
    p.add_argument("--title",default="东方雅物")
    p.add_argument("--names",nargs=6,default=LABELS)
    p.add_argument("--media-only", action="store_true", help="只准备素材和无字粗剪")
    p.add_argument("--font",type=Path)
    p.add_argument("--gsap",type=Path)
    for k in ["mix","output"]:
        p.add_argument("--"+k,type=Path,required=True)
    v = cmd.add_parser("verify")
    v.add_argument("movie",type=Path)
    v.add_argument("--output",type=Path,required=True)
    options = parser.parse_args()
    if not all(shutil.which(k) for k in ("ffprobe","ffmpeg")):
        raise SystemExit("请先准备 FFmpeg 和 ffprobe")
    if options.output.exists():
        raise SystemExit("输出已存在，请另选新目录")
    (prepare if options.action=="prepare" else verify)(options)
