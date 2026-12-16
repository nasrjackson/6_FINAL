// Photoshop: fill a thumbnail template with several titles and export JPEGs for YouTube's A/B test.
// The template needs a text layer named TITLE (or pass "layer"). Run:
//   adobe_run.sh ps examples/ps_thumbnail_variants.jsx \
//     '{"template":"/Users/me/Projects/6_FINAL/channel/thumb.psd","titles":["جربته 30 يوم","مش هترجع زي الأول","الحقيقة الصادمة"],"out":"/Users/me/Projects/6_FINAL/videos/x/renders"}'
(function () {
  if (!ARGS.template || !ARGS.titles || !ARGS.out) throw new Error("need template, titles, out");
  var doc = app.open(File(ARGS.template));
  function find(layers, name) {
    for (var i = 0; i < layers.length; i++) {
      var l = layers[i];
      if (l.name == name) return l;
      if (l.typename == "LayerSet") { var r = find(l.layers, name); if (r) return r; }
    }
    return null;
  }
  var layerName = ARGS.layer || "TITLE";
  var layer = find(doc.layers, layerName);
  if (!layer || layer.kind != LayerKind.TEXT) throw new Error("no text layer named " + layerName);
  var folder = Folder(ARGS.out); if (!folder.exists) folder.create();
  var outs = [];
  for (var i = 0; i < ARGS.titles.length; i++) {
    layer.textItem.contents = ARGS.titles[i];
    var f = File(folder.fsName + "/thumb_" + (i + 1) + ".jpg");
    var o = new JPEGSaveOptions(); o.quality = 10;          // stays under YouTube's 2 MB limit at 1280x720
    doc.saveAs(f, o, true, Extension.LOWERCASE);
    outs.push(f.fsName);
  }
  doc.close(SaveOptions.DONOTSAVECHANGES);
  return outs.join("\n");
})();
