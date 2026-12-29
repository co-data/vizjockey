/* Content of other providers is loaded only after a click on its button. */
(function () {
  'use strict';
  document.querySelectorAll('.embed button').forEach(function (button) {
    button.hidden = false;
    button.addEventListener('click', function () {
      var box = button.closest('.embed'), d = box.dataset, frame = document.createElement('iframe');
      var narrow = box.clientWidth < 500;
      frame.src = d.src;
      frame.title = d.title;
      frame.allowFullscreen = true;
      frame.allow = 'fullscreen; encrypted-media; picture-in-picture';
      frame.referrerPolicy = 'strict-origin-when-cross-origin';
      frame.style.width = narrow || !d.width ? box.clientWidth + 'px' : d.width + 'px';
      frame.style.height = (narrow && d.narrow ? d.narrow : d.height) + 'px';
      box.classList.add('loaded');
      box.replaceChildren(frame);
      frame.focus();
      window.addEventListener('message', function (event) {
        var heights = event.source === frame.contentWindow && event.origin === 'https://datawrapper.dwcdn.net' && event.data && event.data['datawrapper-height'];
        if (heights) Object.keys(heights).forEach(function (id) { frame.style.height = Number(heights[id]) + 'px'; });
      });
    });
  });
})();
