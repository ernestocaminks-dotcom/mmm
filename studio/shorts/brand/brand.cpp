// Channel pictures: the profile photo and the banner. Same actor, same car, same light as the films.
// Drawn mirrored like the motorway shots; brand.py flips them. Needs the engine options --w and --h.
#include "../smokey/smokey.cpp"
namespace {
W avatarShot() {
  auto w = std::make_shared<World>("cityDay"); Look& L = w->look; L.face.cast = "#ffffff"; L.face.key = "#ffffff"; L.face.amt = 1; L.veil = 0; L.haze = 0; w->sun({0.75, 0.75, 0.8});
  N s = group(); s->add(box({14, 14, 0.2}, {0, 1, -0.75}, surf("#ffa400", {.emit = 0.0}))); w->add(s);
  auto a = person(*w, "smokey", {0, 0, 0}); a->key({.t = 0, .dur = 0, .face = "mean", .pose = "hipsHands", .tilt = -6}); a->key({.t = 0.5, .dur = 0.1, .face = "grin", .browR = 14}); a->live(*w); w->nearShadow = {{0, 1.2, 0}, 5};
  w->camera = [](double, Camera& m) { m.pos = {0.02, 1.49, 1.75}; m.lookAt({-0.02, 1.49, 0}); m.fov = 31; }; return w;
}
W bannerShot() {
  auto w = night(0.6); auto c = goldCar(*w); c->put(0, 0, HARD, 0); auto s = person(*w, "smokey", {3.0, 0, HARD - 1.35}, PI / 2 + 0.3); traffic(*w, -60, 0); w->tick([=](double, World& q) { c->headlights(1); lampsAt(q, 0, HARD, 1); q.lamps.push_back({{4.6, 2.3, HARD - 2.2}, hex("#ffdca8"), 1.5, 5}); });
  s->key({.t = 0, .dur = 0, .face = "mean", .pose = "hipsHands", .at = vec3{3.0, 0, HARD - 1.35}, .tilt = -5}); s->live(*w);
  w->camera = [](double, Camera& m) { m.pos = {6.75, 1.36, HARD - 1.95}; m.lookAt({3.0, 1.42, HARD - 1.8}); m.fov = 46; }; return w;
}
}  // namespace
RK_SCENE(brand) { return joinShots({{"avatar", 1, avatarShot}, {"banner", 1, bannerShot}}); }
