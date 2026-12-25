// Draws a harmless hidden mark over every screen of a Mac, so you can see the page find one.
// A small badge in the bottom left corner shows which screens are marked. The mark itself is almost invisible.
// Run: osascript -l JavaScript test/mark-my-mac.js [seconds]   It removes itself (default: 3 minutes).
ObjC.import('Cocoa');
function run(argv) {
  const seconds = Number(argv[0]) || 180, app = $.NSApplication.sharedApplication, keep = [], labels = [];
  app.setActivationPolicy(1); // no Dock icon
  const line = 'TEST MARK  A.TESTER      ', screens = $.NSScreen.screens;
  for (let i = 0; i < screens.count; i++) {
    const f = screens.objectAtIndex(i).frame;
    const w = $.NSWindow.alloc.initWithContentRectStyleMaskBackingDefer(f, 0, 2, false);
    w.setOpaque(false); w.setBackgroundColor($.NSColor.clearColor); w.setIgnoresMouseEvents(true); w.setHasShadow(false);
    w.setLevel(1000); w.setCollectionBehavior(1 | 16 | 256); // above everything, on every desktop, over full-screen apps
    w.setAlphaValue(0.01); // 1% strength
    const t = $.NSTextField.alloc.initWithFrame($.NSMakeRect(0, 0, f.size.width, f.size.height));
    t.setStringValue(line.repeat(400)); t.setFont($.NSFont.boldSystemFontOfSize(40)); t.setTextColor($.NSColor.blackColor);
    t.setBezeled(false); t.setDrawsBackground(false); t.setEditable(false); t.setSelectable(false);
    w.contentView.addSubview(t); w.orderFrontRegardless; keep.push(w);
    const b = $.NSWindow.alloc.initWithContentRectStyleMaskBackingDefer($.NSMakeRect(f.origin.x + 16, f.origin.y + 16, 330, 34), 0, 2, false);
    b.setIgnoresMouseEvents(true); b.setLevel(1001); b.setCollectionBehavior(1 | 16 | 256); b.setBackgroundColor($.NSColor.colorWithSRGBRedGreenBlueAlpha(0.35, 0.17, 0.89, 1));
    const n = $.NSTextField.alloc.initWithFrame($.NSMakeRect(10, 4, 315, 24));
    n.setFont($.NSFont.boldSystemFontOfSize(15)); n.setTextColor($.NSColor.whiteColor); n.setBezeled(false); n.setDrawsBackground(false); n.setEditable(false); n.setSelectable(false);
    n.setStringValue('This screen has a test mark on it'); b.contentView.addSubview(n); b.orderFrontRegardless; labels.push(n);
  }
  const end = $.NSDate.dateWithTimeIntervalSinceNow(seconds);
  while (end.timeIntervalSinceNow > 0) {
    for (const n of labels) n.setStringValue('Test mark on this screen, ' + Math.ceil(end.timeIntervalSinceNow) + ' s left');
    $.NSRunLoop.currentRunLoop.runUntilDate($.NSDate.dateWithTimeIntervalSinceNow(0.5));
  }
  return keep.length + ' screen(s) marked for ' + seconds + ' seconds, now removed';
}
