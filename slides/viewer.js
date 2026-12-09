// PDF スライドビューア（共通）
// 使い方: <div class="pdf-viewer" data-src="slide.pdf"></div>
//         <script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script>
//         <script src="../viewer.js"></script>
(function () {
  pdfjsLib.GlobalWorkerOptions.workerSrc =
    "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js";

  document.querySelectorAll(".pdf-viewer").forEach(function (root) {
    var src = root.dataset.src;
    root.innerHTML =
      '<div class="pv-stage"><canvas></canvas></div>' +
      '<div class="pv-bar">' +
      '<button type="button" class="pv-prev" aria-label="前へ">‹</button>' +
      '<span class="pv-count">- / -</span>' +
      '<button type="button" class="pv-next" aria-label="次へ">›</button>' +
      '<button type="button" class="pv-full" aria-label="全画面">⛶</button>' +
      '<a class="pv-dl" href="' + src + '" download>PDF</a>' +
      "</div>";

    var stage = root.querySelector(".pv-stage");
    var canvas = root.querySelector("canvas");
    var count = root.querySelector(".pv-count");
    var pdf = null, page = 1, rendering = null;

    function render() {
      if (!pdf) return;
      count.textContent = page + " / " + pdf.numPages;
      pdf.getPage(page).then(function (p) {
        var base = p.getViewport({ scale: 1 });
        var scale = Math.min(stage.clientWidth / base.width, (stage.clientHeight || Infinity) / base.height);
        var dpr = window.devicePixelRatio || 1;
        var vp = p.getViewport({ scale: scale * dpr });
        canvas.width = vp.width;
        canvas.height = vp.height;
        canvas.style.width = vp.width / dpr + "px";
        canvas.style.height = vp.height / dpr + "px";
        if (rendering) rendering.cancel();
        rendering = p.render({ canvasContext: canvas.getContext("2d"), viewport: vp });
        rendering.promise.catch(function () {});
      });
    }
    function go(d) {
      if (!pdf) return;
      var n = Math.min(Math.max(page + d, 1), pdf.numPages);
      if (n !== page) { page = n; render(); }
    }

    root.querySelector(".pv-prev").onclick = function () { go(-1); };
    root.querySelector(".pv-next").onclick = function () { go(1); };
    root.querySelector(".pv-full").onclick = function () {
      if (document.fullscreenElement) document.exitFullscreen();
      else if (root.requestFullscreen) root.requestFullscreen();
    };
    // スライド左半分クリックで戻る、右半分で進む
    stage.onclick = function (e) {
      var r = stage.getBoundingClientRect();
      go(e.clientX - r.left < r.width / 2 ? -1 : 1);
    };
    document.addEventListener("keydown", function (e) {
      if (/INPUT|TEXTAREA/.test(e.target.tagName)) return;
      if (e.key === "ArrowRight" || e.key === " " || e.key === "PageDown") { e.preventDefault(); go(1); }
      if (e.key === "ArrowLeft" || e.key === "PageUp") { e.preventDefault(); go(-1); }
    });
    window.addEventListener("resize", render);
    document.addEventListener("fullscreenchange", render);

    pdfjsLib.getDocument(src).promise.then(function (doc) {
      pdf = doc;
      render();
    }, function () {
      count.textContent = "PDFを読み込めませんでした";
    });
  });
})();
