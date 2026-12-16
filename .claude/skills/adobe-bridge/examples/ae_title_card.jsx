// After Effects: an animated title card (Arabic-ready). Run:
//   adobe_run.sh ae examples/ae_title_card.jsx '{"title":"عنوان الحلقة","font":"Cairo-Bold","seconds":4}'
(function () {
  var W = 1920, H = 1080, FPS = 30;
  var title = (ARGS && ARGS.title) || "Title";
  var dur = (ARGS && ARGS.seconds) || 4;
  app.beginUndoGroup("adobe-bridge title card");
  var comp = app.project.items.addComp("Title Card", W, H, 1, dur, FPS);
  comp.layers.addSolid([0.04, 0.06, 0.11], "BG", W, H, 1, dur);

  var t = comp.layers.addText(title);
  var st = t.property("Source Text");
  var doc = st.value;
  doc.fontSize = 120;
  doc.applyFill = true;
  doc.fillColor = [1, 1, 1];
  if (ARGS && ARGS.font) doc.font = ARGS.font;        // PostScript name, e.g. Cairo-Bold
  doc.justification = ParagraphJustification.CENTER_JUSTIFY;
  st.setValue(doc);

  var pos = t.property("Transform").property("Position");
  pos.setValueAtTime(0, [W / 2, H / 2 + 90]);
  pos.setValueAtTime(0.7, [W / 2, H / 2]);
  var op = t.property("Transform").property("Opacity");
  op.setValueAtTime(0, 0);
  op.setValueAtTime(0.45, 100);
  var easeIn = new KeyframeEase(0, 80), easeOut = new KeyframeEase(0, 80);
  for (var k = 1; k <= pos.numKeys; k++) pos.setTemporalEaseAtKey(k, [easeIn], [easeOut]);
  for (var j = 1; j <= op.numKeys; j++) op.setTemporalEaseAtKey(j, [easeIn], [easeOut]);

  // A soft overshoot on scale via expression (cheap "spring")
  t.property("Transform").property("Scale").expression =
    "freq=3;decay=6;t0=0.0;t=time-t0;amp=12*Math.exp(-decay*t)*Math.sin(freq*t*2*Math.PI);[100+amp,100+amp]";

  app.endUndoGroup();
  comp.openInViewer();
  return "created comp '" + comp.name + "' (" + dur + "s)";
})();
