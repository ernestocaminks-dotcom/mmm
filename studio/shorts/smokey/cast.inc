// Own characters for this film. apply_cast.py puts them into a COPY of the engine's people_cast.cpp.
/** Black racing jacket, gold stripes, red tee. */
static void raceJacket(Canvas& c, const Body& b, double yaw) {
  const Rgba seam("#101018"), gold("#f0b429"), ink(INK); const double h = b.h, x = front(yaw), end = h * 0.9;
  weave(c, b, seam, Rgba("#4a4a5c"), 7); trousers(c, end, "#4b5a86");
  for (int s : {-1, 1}) { penStroke(c, {{x * 0.6 + s * 40, -8}, {x * 0.5 + s * 44, h * 0.45}, {x * 0.5 + s * 48, end}}, gold, 11, 0.9); }
  c.fillStyle(gold); c.fillRect(-150, end - 13, 300, 10);
  piece(c, [&] { poly(c, {{x - 25, -20}, {x + 25, -20}, {x + 2, 56}, {x - 2, 56}}); }, Rgba("#d8382a"), ink, 1, 1);
  line(c, {{x, 54}, {x * 0.9, end}}, gold, 4);
  for (int s : {-1, 1}) { Pts f{{x + s * 22, -20, 1}, {x + s * 42, -16, 1}, {x + s * 38, 18}, {x + s * 3, 58, 1}, {x + s * 13, 22}}; piece(c, [&] { curve(c, f); }, Rgba("#34344a"), ink, 1.1, 2.6); }
}
/** Dark uniform under a yellow high-visibility vest. */
static void policeVest(Canvas& c, const Body& b, double yaw) {
  const Rgba ink(INK), silver("#e9eef2"); const double h = b.h, x = front(yaw), end = h * 0.9; trousers(c, end, "#1d2438");
  piece(c, [&] { poly(c, {{x - 26, -20}, {x + 26, -20}, {x + 2, 60}, {x - 2, 60}}); }, Rgba("#f4f6fa"), ink, 1, 1); piece(c, [&] { poly(c, {{x - 7, 2}, {x + 7, 2}, {x + 9, 48}, {x, 58}, {x - 9, 48}}); }, Rgba("#1d2438"), ink, 1, 1);
  for (double y : {0.5, 0.72}) { c.fillStyle(silver); c.fillRect(-150, h * y, 300, 15); line(c, {{-90, h * y}, {90, h * y}}, Rgba("#8f9a2a"), 2, false); line(c, {{-90, h * y + 15}, {90, h * y + 15}}, Rgba("#8f9a2a"), 2, false); }
  line(c, {{x, 60}, {x, end}}, ink, 3); piece(c, [&] { c.beginPath(); c.roundRect(x + 22, 38, 26, 15, 3); }, Rgba("#1d2438"), ink, 1, 1.4);
}
/** White robe, purple sash, gold trim. */
static void royalRobe(Canvas& c, const Body& b, double yaw) {
  const Rgba gold("#f0b429"), ink(INK); const double h = b.h, x = front(yaw); weave(c, b, Rgba("#4b2a7c"), Rgba("#a57be0"), 9);
  piece(c, [&] { poly(c, {{x - 30, -20}, {x + 30, -20}, {x + 14, h}, {x - 14, h}}); }, Rgba("#f8f2e4"), ink, 1.2, 1.6);
  for (int s : {-1, 1}) penStroke(c, {{x + s * 32, -14}, {x + s * 24, h * 0.5}, {x + s * 15, h}}, gold, 8, 0.9);
  for (int i = 0; i < 4; i++) button(c, x, h * (0.25 + i * 0.17), 5, gold);
}
/** Peaked cap with a chequered band. */
static void policeCap(Canvas& c, double yaw, double pitch) {
  const Rgba ink(INK), navy("#20283f"); const double x = clamp(yaw, -1.2, 1.2) * 16, y = -58 + pitch * 26;
  piece(c, [&] { curve(c, {{x * 0.4 - 96, y + 4, 1}, {x * 0.4 - 122, y - 44}, {x * 0.4 - 70, y - 82}, {x * 0.4, y - 92}, {x * 0.4 + 70, y - 82}, {x * 0.4 + 122, y - 44}, {x * 0.4 + 96, y + 4, 1}}); }, navy, ink, 5, 8);
  piece(c, [&] { curve(c, {{x * 0.4 - 98, y - 22, 1}, {x * 0.4, y - 12}, {x * 0.4 + 98, y - 22, 1}, {x * 0.4 + 97, y + 8, 1}, {x * 0.4, y + 20}, {x * 0.4 - 97, y + 8, 1}}); }, Rgba("#f4f6fa"), ink, 3, 4);
  for (int r = 0; r < 2; r++) for (int i = -6; i < 7; i++) if ((i + r) & 1) { double u = i * 15.0, k = 1 - (u / 98) * (u / 98); c.fillStyle(ink); c.fillRect(x * 0.4 + u - 7, y - 21 + 9 * k + r * 14, 14.5, 14); }
  piece(c, [&] { curve(c, {{x - 84, y + 6, 1}, {x, y + 18}, {x + 84, y + 6, 1}, {x + 62, y + 34}, {x, y + 44}, {x - 62, y + 34}}); }, Rgba("#11141f"), ink, 3, 4);
  piece(c, [&] { c.beginPath(); c.ellipse(x * 0.9, y - 48, 15, 17, 0, 0, 2 * PI); }, Rgba("#e9eef2"), ink, 3, 4);
}
static void darkMoustache(Canvas& c, double yaw, double pitch) {
  vec3 p = onHead(0, 42, yaw, pitch); double k = clamp(p.z / 106, 0.2, 1.0); at(c, {.x = p.x, .y = p.y, .sx = k, .sy = 1}, [&] { curve(c, {{0, -10, 1}, {22, -14}, {46, 0}, {58, 16, 1}, {34, 15}, {0, 5}, {-34, 15}, {-58, 16, 1}, {-46, 0}, {-22, -14}}); paint(c, bothInk(Rgba("#8a4b22"), Rgba(INK), 5)); });
}
static void crown(Canvas& c, double yaw, double pitch) {
  const Rgba ink(INK), gold("#f7bf2e"); const double x = clamp(yaw, -1.2, 1.2) * 12, y = -66 + pitch * 24;
  piece(c, [&] { poly(c, {{x - 74, y + 6}, {x - 86, y - 70}, {x - 44, y - 34}, {x, y - 88}, {x + 44, y - 34}, {x + 86, y - 70}, {x + 74, y + 6}}); }, gold, ink, 5, 8);
  for (int i = -1; i < 2; i++) { ell(c, x + i * 44, y - 12, 9, 11, 0, bothInk(Rgba(i ? "#3aa0e8" : "#e0344a"), ink, 4)); } for (double q : {-86., 0., 86.}) ell(c, x + q, q ? y - 74 : y - 92, 9, 9, 0, bothInk(Rgba("#fff3c4"), ink, 4));
}
