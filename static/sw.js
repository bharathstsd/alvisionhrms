self.addEventListener("install", event => {
  event.waitUntil(
    caches.open("hrms-v1").then(cache => {
      return cache.addAll([
        "/login/",
        "/static/css/app.css"
      ]);
    })
  );
});

self.addEventListener("fetch", event => {
  event.respondWith(
    caches.match(event.request).then(resp => {
      return resp || fetch(event.request);
    })
  );
});
