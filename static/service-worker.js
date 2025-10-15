const CACHE_NAME = "sirkar-sons-pos-v1";
const urlsToCache = [
  "/",
  "/static/js/main.js",
  "/static/manifest.json",
  "/static/favicon.ico",
  "/static/android-chrome-192x192.png",
  "/static/android-chrome-512x512.png",
  "/static/logo.png"
];

self.addEventListener("install", event => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then(cache => {
        console.log("Caching app assets...");
        return cache.addAll(urlsToCache);
      })
  );
});

self.addEventListener("fetch", event => {
  event.respondWith(
    caches.match(event.request)
      .then(response => {
        return response || fetch(event.request);
      })
  );
});

self.addEventListener("activate", event => {
  event.waitUntil(
    caches.keys().then(keyList => {
      return Promise.all(
        keyList.map(key => {
          if (key !== CACHE_NAME) {
            console.log("Deleting old cache:", key);
            return caches.delete(key);
          }
        })
      );
    })
  );
});
