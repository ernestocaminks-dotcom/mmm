"""Cinematic rendering for a COPY of the cartoon engine: python cinema.py /path/to/engine_copy
Adds: sky shadow (soft contact under cars and people), mirrored floors, flake paint, light shafts, background depth, surface and cloth texture, a gentle grade.
Run once on a fresh copy that already went through apply_cast.py. Characters keep their drawing; only their light and surface change."""
import sys,pathlib
R=pathlib.Path(sys.argv[1])/"engine/src/rk"
def sub(f,pairs):
    p=R/f;s=p.read_text()
    for a,b in pairs:
        assert s.count(a)==1,(f,s.count(a),a[:90]);s=s.replace(a,b)
    p.write_text(s)
sub("scene.h",[("  double fade = 1, flash = 0;","  struct Cine { double refl = 0, shafts = 0, dof = 0, micro = 1, indoor = 0, top = 1, grade = 1, form = 1; } cine;  // cinematic extras: mirrored floor, light shafts, background blur, surface texture, room reflections, soft shadow from above, final grade, body light on figures\n  double fade = 1, flash = 0;")])
sub("shaders.h",[
# ---- soft shadow from above
("// contact-hardening: sharp where things touch",r"""uniform sampler2D topMap; uniform mat4 topMat; uniform vec4 topPar; // x: 1 / metres across, y: 1 / map size, z: depth in metres, w: strength
float skyVis(vec3 wp, vec3 n){ if (topPar.w <= 0.0) return 1.0; vec3 c = (topMat * vec4(wp + n * 0.02, 1.0)).xyz; vec2 e = abs(c.xy - 0.5); float k = 1.0 - smoothstep(0.42, 0.49, max(e.x, e.y)); if (k <= 0.0 || c.z < 0.0 || c.z > 1.0) return 1.0; float phi = ign(gl_FragCoord.xy + 17.0) * 6.2831853, s = 0.0;
  for (int i = 0; i < 20; i++) { float r = i < 8 ? 0.22 : 0.85; vec2 v = i < 8 ? vogel(i, 8.0, phi) : vogel(i - 8, 12.0, phi + 1.3); float d = textureLod(topMap, c.xy + v * r * topPar.x, 0.0).r, h = (c.z - d) * topPar.z; if (h > 0.03) s += h / sqrt(h * h + dot(v, v) * r * r) * exp(-h * 0.42) * (i < 8 ? 0.05 : 0.0585); }
  return 1.0 - k * topPar.w * clamp(s, 0.0, 1.0); }
// contact-hardening: sharp where things touch"""),
# ---- mesh
("uniform int pat, special; uniform bool hasMap","uniform sampler2D reflTex; uniform vec2 scr, litScr; uniform float reflK, micro, indoor, form; uniform bool reflPass, localPat;\nuniform int pat, special; uniform bool hasMap"),
("// what a shiny surface mirrors:",r"""// fine relief of a surface, in metres of its own space: x = height, y = tone
vec2 relief(vec2 q){ float a = fadeP(9.0), b = fadeP(34.0), d = fadeP(110.0);
  if (pat == 9) { float s = 1.0; vec2 k = vec2(q.x * 2.2, q.y * 30.0); return vec2(0.55 * vn(k) * a + 0.45 * vn(k * vec2(2.7, 2.6) + 5.0) * b, 0.5 * vn(k * vec2(1.0, 0.5) + 9.0) + 0.5 * vn(k * vec2(3.0, 3.1)) * b); }
  if (pat == 14 || rough < 0.6) { return vec2(0.5 * vn(vec2(q.x * 6.0, q.y * 160.0)) * d, 0.6 * vn(q * 3.0) + 0.4 * vn(vec2(q.x * 4.0, q.y * 120.0)) * d); }
  float n = vn(q * 11.0) * a, m = vn(q * 37.0 + 3.0) * b, f = vn(q * 118.0) * d, w = vn(q * 1.3 + 8.0); float pit = smoothstep(0.88, 0.96, vn(q * 23.0 + 11.0)) * b * (localPat ? 0.0 : 0.6); return vec2(0.42 * n + 0.34 * m + 0.24 * f - 0.8 * pit, 0.55 * w + 0.2 * n + 0.15 * m + 0.10 * f - 0.5 * pit); }
// a workshop seen in paint: bright wall, windows, long lamps overhead, pale floor. Takes its brightness from the room's own light
vec3 room(vec3 r){ vec3 wl = (side * 0.9 + sunK * 0.10) * vec3(0.92, 0.84, 0.74), fl = (up * 0.5 + sunK * 0.16) * vec3(0.72, 0.72, 0.80), ce = side * vec3(0.16, 0.15, 0.20); float az = atan(r.z, r.x), y = r.y; float beam = smoothstep(0.02, 0.05, abs(fract(az * 1.6) - 0.5)); vec3 s = wl * mix(0.45, 1.0, beam) * mix(0.65, 1.1, smoothstep(0.0, 0.35, y));
  vec2 g = vec2(fract(az * 0.8 + 0.2) - 0.5, y - 0.30); float win = (1.0 - smoothstep(0.13, 0.15, abs(g.x))) * (1.0 - smoothstep(0.09, 0.105, abs(g.y))) * smoothstep(0.004, 0.010, abs(g.x)); s = mix(s, up * 1.6 + sunK * 0.55 + vec3(0.02), win);
  s = mix(s, ce, smoothstep(0.42, 0.60, y)); if (y > 0.25) { vec2 p = r.xz / y; float st = (1.0 - smoothstep(0.10, 0.17, abs(abs(p.y) - 0.75))) * (1.0 - smoothstep(0.75, 0.95, abs(fract(p.x * 0.35) * 2.0 - 1.0))); s += st * (side * 2.2 + up * 1.2 + sunK * 0.65) * vec3(1.0, 0.93, 0.80); }
  return mix(fl * mix(0.35, 1.0, smoothstep(0.0, -0.5, y)), s, smoothstep(-0.05, 0.01, y)); }
// what a shiny surface mirrors:"""),
("  float a = t.a * opacity; if (alphaTest","  if (reflPass && vWP.y < 0.022) discard;\n  float a = t.a * opacity; if (alphaTest"),
("if (special == 1) { if (t.a < 0.04) discard; float lit = sunShadow(vWP, sunDir * 0.5); vec3 c = tc * mix(castCol, vec3(1.0), lit) * mulCol;",r"""if (special == 1) { if (t.a < 0.04 || (reflPass && vWP.y < 0.022)) discard; float lit = sunShadow(vWP, sunDir * 0.5); vec3 c = tc * mix(castCol, vec3(1.0), lit) * mulCol;
    if (form > 0.0 && !reflPass) { vec2 ts = vec2(textureSize(map, 0)), T = vUv * ts; float tw = max(fwidth(T.x), fwidth(T.y)), Y = dot(tc, vec3(0.2126, 0.7152, 0.0722)); vec2 px1 = litScr / ts * vec2(1.0, 1.0);
      float la = 0.0, da = 0.0; for (int i = 1; i <= 4; i++) { float k = float(i) * 13.0; la += texture(map, vec2(vUv.x + px1.x * k, 1.0 - vUv.y - px1.y * k)).a; da += texture(map, vec2(vUv.x - px1.x * k, 1.0 - vUv.y + px1.y * k)).a; } la = 1.0 - la * 0.25; da = 1.0 - da * 0.25;  // how near the lit edge and the shaded edge of the body this point is
      float skin = smoothstep(1.12, 1.35, tc.r / max(tc.g, 1e-3)) * smoothstep(1.25, 1.7, tc.g / max(tc.b, 1e-3)) * smoothstep(0.16, 0.30, Y), solidK = smoothstep(0.004, 0.02, Y);
      float per = 5.0, f1 = 1.0 - smoothstep(0.22, 0.55, tw / per), f2 = 1.0 - smoothstep(0.3, 0.9, tw * 0.09); float tw1 = sin((T.x + T.y) * 6.2832 / per) * 0.6 + sin((T.x - T.y) * 6.2832 / (per * 2.0)) * 0.4, fold = vn(T * vec2(0.020, 0.011) + 3.0) - 0.5, fuzz = vn(T * 0.30) - 0.5, pore = vn(T * 0.42 + 9.0) - 0.5, tone = vn(T * 0.016 + 5.0) - 0.5;
      float cloth = (1.0 + 0.13 * tw1 * f1) * (1.0 + 0.26 * fold + 0.10 * fuzz * f2), sk = 1.0 + 0.055 * pore * f2 + 0.05 * tone; c *= mix(1.0, mix(cloth, sk, skin), form * solidK);
      float body = smoothstep(0.0, 0.9, da); c *= 1.0 - form * 0.36 * body * mix(vec3(1.0), vec3(0.62, 0.80, 0.86), skin); c *= 1.0 + form * smoothstep(0.05, 0.9, la) * mix(0.10, 0.34, lit) * vec3(1.05, 0.98, 0.86);
      vec3 lp = vec3(0.0); for (int i = 0; i < int(lampN); i++) { vec3 L = lampP[i].xyz - vWP; float d = length(L), k = clamp(1.0 - pow(d / lampP[i].w, 4.0), 0.0, 1.0); lp += lampC[i].rgb * k * k / max(d * d, 0.8); } c += tc * form * 0.05 * min(lp, vec3(1.6)); }"""),
("  if (duo > 0.0) c *= mix(1.0 - duo",r"""  bool mirror = env >= 0.18 && rough < 0.34; bool paint = env >= 0.18 && env < 0.45 && rough < 0.34 && metal <= 0.0 && dot(col, vec3(0.333)) > 0.04; float gloss = 0.0;
  if (micro > 0.0 && !reflPass && !mirror && emit < 0.5 && !hasMap) { vec2 h0 = relief(q); float e = max(0.004, gW), hx = relief(q + vec2(e, 0.0)).x, hy = relief(q + vec2(0.0, e)).x; vec2 g2 = (h0.x - vec2(hx, hy)) / e; float amt = micro * (localPat ? 0.3 : 0.8) * (pat == 9 ? 0.012 : rough < 0.6 ? 0.004 : 0.010); vec3 g = an.y > 0.6 ? vec3(g2.x, 0.0, g2.y) : an.x > an.z ? vec3(0.0, g2.y, g2.x) : vec3(g2.x, g2.y, 0.0); N = normalize(N + clamp(g * amt, -0.35, 0.35)); c *= 1.0 + micro * (h0.y - 0.45) * (rough < 0.6 ? 0.16 : localPat ? 0.20 : 0.32); gloss = h0.y; }
  if (duo > 0.0) c *= mix(1.0 - duo"""),
("vec3 E = side + (up - side) * max(N.y, 0.0) + (low - side) * max(-N.y, 0.0);","float vis = reflPass ? 1.0 : skyVis(vWP, N); vec3 E = (side + (up - side) * max(N.y, 0.0) + (low - side) * max(-N.y, 0.0)) * mix(vec3(0.16, 0.15, 0.22), vec3(1.0), vis); if (paint) c *= mix(1.22, 0.50, pow(1.0 - nv, 1.6));"),
("r += dif * lampC[i].rgb * max(dot(N, L), 0.0) * pow(max(d, 0.05), -1.8) * w * w; }",r"""float at = pow(max(d, 0.05), -1.8) * w * w; at *= smoothstep(-0.02, 0.22, dot(normalize(vWN), L) * (gl_FrontFacing ? 1.0 : -1.0)); r += dif * lampC[i].rgb * max(dot(N, L), 0.0) * at * mix(0.45, 1.0, vis); if (paint || spec > 0.0) { vec3 H = normalize(V + L); r += lampC[i].rgb * min(at, 2.0) * (paint ? 0.9 * pow(max(dot(N, H), 0.0), 220.0) + 0.10 * c * pow(max(dot(N, H), 0.0), 14.0) : vec3(0.25 * spec * pow(max(dot(N, H), 0.0), 60.0))); } }
    if (paint && !reflPass) { vec2 cell = q * 210.0, id = floor(cell); vec3 j = vec3(h21(id), h21(id + 31.7), h21(id + 73.1)) - 0.5; float ff = fadeP(210.0), ds = length(fract(cell) - 0.5); vec3 Nf = normalize(N + j * 0.55), H = normalize(V + sunDir); float sp = pow(max(dot(Nf, H), 0.0), 40.0) * (1.0 - smoothstep(0.25, 0.5, ds)); r += c * (sunK * nl * sh * 1.6 + E * 0.9) * sp * ff; r += c * sunK * nl * sh * 0.30 * pow(max(dot(N, H), 0.0), 9.0); }  // metal flakes under the lacquer, then the wide glow they give together"""),
("k = env * mix(0.28, 1.0, f); vec3 e = around(reflect(-V, N));","k = paint ? mix(0.16, 0.85, f) : env * mix(0.28, 1.0, f); vec3 rd = reflect(-V, N), e = indoor > 0.5 ? room(rd) : around(rd); e *= mix(0.45, 1.0, vis);"),
("  r += glow + emitCol * emit",r"""  if (reflK > 0.0 && !reflPass && vWN.y > 0.95 && vWP.y < 0.03) { float nv = max(dot(vec3(0.0, 1.0, 0.0), V), 1e-3), ph = ign(gl_FragCoord.xy + 5.0) * 6.2831853; vec2 u = gl_FragCoord.xy / scr + N.xz * 0.030; vec3 m = vec3(0.0); float wear = smoothstep(0.30, 0.62, gloss); vec2 rr = mix(vec2(0.022, 0.030), vec2(0.004, 0.008), wear); for (int i = 0; i < 10; i++) m += min(textureLod(reflTex, u + vogel(i, 10.0, ph) * rr, 0.0).rgb, vec3(6.0)); m *= 0.1; float k = reflK * mix(0.13, 0.75, pow(1.0 - nv, 3.0)) * mix(0.55, 1.15, wear); r = r * (1.0 - k * 0.55) + m * k; }
  r += glow + emitCol * emit"""),
# ---- finishing: shafts and stronger contact
("uniform float capOn, soft,","uniform sampler2D tSh; uniform float shK; uniform float capOn, soft,"),
("vec3 s = aces(c * expo);","vec3 shf = shK > 0.0 ? texture(tSh, p).rgb * shK : vec3(0.0); vec3 s = aces((c + shf) * expo); if (card > 0.0) c += min(shf * expo * 0.45, vec3(0.22)) * card;"),
("inline const char* FINAL_FS = R\"(",r"""// sunlight standing in the dusty air: walks from the eye to the surface and counts how much of the way is lit
inline const char* SHAFT_FS = R"(
in vec2 vUv; out vec4 o; uniform sampler2D tD, s0, s1; uniform mat4 invVP, shM0, shM1; uniform vec3 eye, sunDir, sunK; uniform float skyT;
void main(){ float dv = texture(tD, vUv).r; vec4 h = invVP * vec4(vec3(vUv, dv) * 2.0 - 1.0, 1.0); vec3 e = h.xyz / h.w - eye; float len = min(length(e), 13.0); vec3 v = normalize(e); float st = len / 22.0, a = 0.0, ph = ign(gl_FragCoord.xy); for (int i = 0; i < 22; i++) { vec3 p = eye + v * (float(i) + ph) * st; vec3 c = (shM0 * vec4(p, 1.0)).xyz; float l; vec2 b = abs(c.xy - 0.5); if (max(b.x, b.y) < 0.49 && c.z < 1.0) l = step(c.z, textureLod(s0, c.xy, 0.0).r + 0.0004); else { c = (shM1 * vec4(p, 1.0)).xyz; l = step(c.z, textureLod(s1, c.xy, 0.0).r + 0.0004); } a += l * (0.55 + 0.9 * vn3(p * 0.9 + vec3(skyT * 0.10, skyT * 0.04, 0.0))) * st; }
  float mu = dot(v, sunDir); o = vec4(sunK * a * 0.0040 * (0.45 + 1.5 * pow(max(mu, 0.0), 3.0)), 1.0); }
)";
// background softness and the last grade: cool deep shadows, warm lights, a gentle S
inline const char* DOF_FS = R"(
in vec2 vUv; out vec4 o; uniform sampler2D t, tD; uniform vec2 px; uniform float focus, dofK, grade; float coc(vec2 u){ float z = 1.0 / iz(tD, u); return dofK * smoothstep(focus * 1.12, focus * 2.4, z); }
float ign2(vec2 p){ return fract(52.9829189 * fract(dot(p, vec2(0.06711056, 0.00583715)))); }
void main(){ vec3 c = texture(t, vUv).rgb; float k = dofK > 0.0 ? coc(vUv) : 0.0; if (k > 0.4) { vec3 s = c * c; float w = 1.0, ph = ign2(gl_FragCoord.xy) * 6.2832; for (int i = 0; i < 28; i++) { float r = sqrt((float(i) + 0.5) / 28.0) * k, a = float(i) * 2.399963 + ph; vec2 u = vUv + vec2(cos(a), sin(a)) * r * px; float q = smoothstep(r - 0.8, r + 0.4, coc(u)); vec3 x = texture(t, u).rgb; s += x * x * q; w += q; } c = sqrt(s / w); }
  if (grade > 0.0) { vec3 g = c; float Y = dot(g, vec3(0.2126, 0.7152, 0.0722)); g = mix(g, g * g * (3.0 - 2.0 * g), 0.55); g *= mix(vec3(0.95, 0.97, 1.07), vec3(1.025, 1.0, 0.965), smoothstep(0.12, 0.72, Y)); vec2 q = vUv - vec2(0.5, 0.52); g *= 1.0 - 0.20 * smoothstep(0.10, 0.55, dot(q, q) * 1.5); c = mix(c, clamp(g, 0.0, 1.0), grade); } o = vec4(c, 1.0); }
)";
inline const char* FINAL_FS = R"("""),
("float a = gather(c, gx, gy, 0.16, 0.045, phi), b = gather(c, gx, gy, 0.6, 0.11, phi + 1.7); o = vec4(vec3(mix(clamp(1.0 - a * 0.75 - b * 0.42, 0.0, 1.0)","float a = gather(c, gx, gy, 0.16, 0.045, phi), b = gather(c, gx, gy, 0.6, 0.11, phi + 1.7); o = vec4(vec3(mix(clamp((1.0 - a * 0.85) * (1.0 - b * 0.62), 0.0, 1.0)"),
])
sub("render.cpp",[
("ao, aob, pre, blur, fin;","ao, aob, pre, blur, fin, shaft, dofp;"),("Target a1, a2,","Target rfl, sha, shb, out2; GLuint rflDep, topFbo, topTex; Target a1, a2,"),
('fin = Prog(QUAD_VS, V + LIN + FINAL_FS, "final");','fin = Prog(QUAD_VS, V + LIN + FINAL_FS, "final"); shaft = Prog(QUAD_VS, V + COMMON + SHAFT_FS, "shafts"); dofp = Prog(QUAD_VS, V + LIN + DOF_FS, "depth of field");'),
("out = target(o.w, o.h, GL_RGBA8);",'out = target(o.w, o.h, GL_RGBA8); out2 = target(o.w, o.h, GL_RGBA8); sha = target(o.w / 2, o.h / 2); shb = target(o.w / 2, o.h / 2); rfl = target(o.w, o.h); glGenRenderbuffers(1, &rflDep); glBindRenderbuffer(GL_RENDERBUFFER, rflDep); glRenderbufferStorage(GL_RENDERBUFFER, GL_DEPTH_COMPONENT32F, o.w, o.h); glBindFramebuffer(GL_FRAMEBUFFER, rfl.fbo); glFramebufferRenderbuffer(GL_FRAMEBUFFER, GL_DEPTH_ATTACHMENT, GL_RENDERBUFFER, rflDep); check("mirror"); const int TS = 1536; glGenTextures(1, &topTex); glBindTexture(GL_TEXTURE_2D, topTex); glTexImage2D(GL_TEXTURE_2D, 0, GL_DEPTH_COMPONENT32F, TS, TS, 0, GL_DEPTH_COMPONENT, GL_FLOAT, nullptr); par(GL_NEAREST); glGenFramebuffers(1, &topFbo); glBindFramebuffer(GL_FRAMEBUFFER, topFbo); glFramebufferTexture2D(GL_FRAMEBUFFER, GL_DEPTH_ATTACHMENT, GL_TEXTURE_2D, topTex, 0); glDrawBuffer(GL_NONE); glReadBuffer(GL_NONE); check("top");'),
("  glDisable(GL_DEPTH_CLAMP);\n",r"""  glDisable(GL_DEPTH_CLAMP);
  // the same from straight above, only things between the floor and 3 metres: soft shadow of the whole sky (or ceiling)
  const auto& X = w.cine; ShadowBox tb{{w.nearShadow.at.x, 1.45, w.nearShadow.at.z}, std::min(14.0, std::max(6.0, w.nearShadow.size)), 3.3, 0}; mat4 TS = Impl::shadowVP(tb, normalize(vec3{0.004, 1, 0.003}), 1536), TM = half * TS; glBindFramebuffer(GL_FRAMEBUFFER, g.topFbo); glViewport(0, 0, 1536, 1536); glClear(GL_DEPTH_BUFFER_BIT); if (X.top > 0) { g.depth.m4("VP", TS); for (auto& d : g.solid) { if (!d.n->cast) continue; GpuGeo& q = g.geo(d.n->geo); if (!Impl::inside(TS, d.n, q)) continue; g.depth.m4("M", d.n->world); g.depth.i("isInst", !d.n->inst.empty()); g.depth.f("alphaTest", 0); g.issue(d.n, q); } }
"""),
("  g.lastMat = nullptr; auto draw = [&](Draw& d) {",r"""  p.i("topMap", 3); p.i("reflTex", 4); g.bind(3, g.topTex); p.m4("topMat", TM); p.v4("topPar", 1 / tb.size, 1 / 1536.0, tb.depth, X.top); p.v2("scr", g.sw, g.sh); p.f("micro", X.micro); p.f("indoor", X.indoor); p.f("form", X.form); { vec3 q = view.dir(w.sunDir); double l = std::max(1e-6, std::hypot(q.x, q.y)); p.v2("litScr", q.x / l, q.y / l); }
  if (X.refl > 0) {  // the room upside down below the floor, for polished concrete
    p.i("reflPass", 1); p.f("reflK", 0); g.bind(4, g.white); glBindFramebuffer(GL_FRAMEBUFFER, g.rfl.fbo); glViewport(0, 0, g.rfl.w, g.rfl.h); glClearColor(0.02f, 0.02f, 0.04f, 0); glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT); mat4 MV = VP * mat4::scale({1, -1, 1}); p.m4("VP", MV); p.v3("eye", {cam.pos.x, -cam.pos.y, cam.pos.z}); glFrontFace(GL_CW); g.lastMat = nullptr;
    auto rd = [&](Draw& d) { GpuGeo& q = g.geo(d.n->geo); if (!Impl::inside(MV, d.n, q)) return; g.material(d.m); p.m4("M", d.n->world); p.i("isInst", !d.n->inst.empty()); if (!d.n->inst.empty() && d.n->instCol.empty()) glVertexAttrib3f(7, 1, 1, 1); g.issue(d.n, q); }; for (auto& d : g.solid) rd(d); for (auto& d : g.clear) if (d.m->special != 2 && d.m->special != 3) rd(d);
    glFrontFace(GL_CCW); glDepthMask(GL_TRUE); glColorMask(1, 1, 1, 1); glDisable(GL_BLEND); glDisable(GL_POLYGON_OFFSET_FILL); p.m4("VP", VP); p.v3("eye", cam.pos); glBindFramebuffer(GL_FRAMEBUFFER, g.msFbo); glViewport(0, 0, g.sw, g.sh); g.bind(4, g.rfl.tex); }
  p.i("reflPass", 0); p.f("reflK", X.refl);
  g.lastMat = nullptr; auto draw = [&](Draw& d) {"""),
("  bool hasCap = g.caption(caption);",r"""  if (X.shafts > 0) { Prog& s = g.shaft; s.use(); s.f("z", 0); s.i("tD", 0); s.i("s0", 1); s.i("s1", 2); g.bind(0, g.dep); g.bind(1, g.shTex[0]); g.bind(2, g.shTex[1]); s.m4("invVP", inverse(VP)); s.m4("shM0", SM[0]); s.m4("shM1", SM[1]); s.v3("eye", cam.pos); s.v3("sunDir", w.sunDir); s.c3("sunK", sun * L.sun.k); s.f("skyT", w.time); g.full(g.sha); g.blur.use(); g.blur.i("t", 0); g.blur.f("z", 0); for (int j = 0; j < 2; j++) { g.bind(0, g.sha.tex); g.blur.v2("dir", 1.6 / g.sha.w, 0); g.full(g.shb); g.bind(0, g.shb.tex); g.blur.v2("dir", 0, 1.6 / g.sha.h); g.full(g.sha); } }
  bool hasCap = g.caption(caption);"""),
('  f.f("fade", w.fade);','  f.i("tSh", 7); g.bind(7, g.sha.tex); f.f("shK", X.shafts); f.f("fade", w.fade);'),
('0.5)); g.full(g.out);','0.5)); g.full(g.out);\n  { Prog& d = g.dofp; nf(d); d.i("t", 0); d.i("tD", 1); g.bind(1, g.dep); g.bind(0, g.out.tex); d.v2("px", 1 / W, 1 / H); d.f("dofK", X.dof * W / 1080); d.f("grade", X.grade); d.f("focus", std::max(1.2, length(w.nearShadow.at - cam.pos))); g.full(g.out2); }'),
("glBindFramebuffer(GL_FRAMEBUFFER, g.out.fbo); glPixelStorei","glBindFramebuffer(GL_FRAMEBUFFER, g.out2.fbo); glPixelStorei"),
])
print("cinematic rendering added")
