// Draws a harmless hidden mark over every screen of a Mac, so you can see the page find one.
// Run: osascript -l JavaScript test/mark-my-mac.js [seconds]   It removes itself (default: 3 minutes).
ObjC.import('Cocoa');
function run(argv) {
  const seconds = Number(argv[0]) || 180, app = $.NSApplication.sharedApplication, keep = [];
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
  }
  const end = $.NSDate.dateWithTimeIntervalSinceNow(seconds);
  while (end.timeIntervalSinceNow > 0) $.NSRunLoop.currentRunLoop.runUntilDate($.NSDate.dateWithTimeIntervalSinceNow(0.2));
  return keep.length + ' screen(s) marked for ' + seconds + ' seconds, now removed';
}
