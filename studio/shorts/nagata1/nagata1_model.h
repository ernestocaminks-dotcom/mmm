// Reads a model written by glb2mdl.py: one mesh with one colour picture. Front looks along +x, wheels stand on y = 0.
#pragma once
#include "kit.h"
#include <cstdio>
#include <stdexcept>
namespace rk {
inline N model(const std::string& path, Surf s = {}) {
  std::unique_ptr<FILE, int (*)(FILE*)> f(fopen(path.c_str(), "rb"), fclose); char m[4]; uint32_t h[4];
  auto get = [&](void* p, size_t n) { if (fread(p, 1, n, f.get()) != n) throw std::runtime_error("model is cut short: " + path); };
  if (!f) throw std::runtime_error("no model: " + path);
  get(m, 4); if (std::string(m, 4) != "MDL1") throw std::runtime_error("not a model: " + path);
  get(h, 16); static_assert(sizeof(Vertex) == 32); auto g = geometry(); g->v.resize(h[0]); g->i.resize(h[1]); get(g->v.data(), h[0] * 32ull); get(g->i.data(), h[1] * 4ull);
  auto t = std::make_shared<Texture>(h[2], h[3]); t->repeat = true; get(t->c.px.data(), h[2] * 4ull * h[3]); s.map = t; s.local = true; s.pattern = Pat::None; s.key = path; return mesh(g, surf("#ffffff", s));
}
}
