# Is my screen marked?

Some companies hide your name on your screen in ink you can't see, so a screenshot leads back to you. This page turns the light on.

**[Try it in your browser](https://megadjou.github.io/is-my-screen-marked/)**

![Two test cards, one with a hidden name and one with a hidden code, and what the page found on each.](docs/demo.png)

*The marks in this picture are our own, made by the page's demo. Some marks are a name, others are a code that only looks like a pattern.*

## Use it

1. Open [the page](https://megadjou.github.io/is-my-screen-marked/) and show the test card.
2. Take a screenshot of the whole screen.
3. Paste it back into the page.

It's one file. Nothing is uploaded: the page's own security rule blocks every connection. Save `index.html` and it works with the internet off.

## How it works

The card uses eight colours, thousands of times each. Your screen may change a colour (night mode makes white look orange), but it changes every white the same way. If one white is different from the others, something was drawn on top of it.

A second screenshot tells a steady pattern from random noise.

## What it can't do

- **"Nothing" is not proof.** It means nothing was drawn over this page, at that moment, in that screenshot.
- It can't see marks that only appear in phone photos, or marks inside another app's window.
- It can't check a remote desktop from outside. Open the page inside it. If the picture arrives squeezed, it says it can't tell.
- It can't say what a pattern means. Screen filters and other programs can also draw on top.
- It finds marks. It doesn't decode whose they are, and it doesn't remove them.

On a work computer, check the rules first. The company may see which pages you open.

## What has been tested

In Chromium, at four screen scales: names at 1% and 0.4% strength, 400 single pixels changed by one step, night mode, a mouse pointer, two monitors, a phone-size screen, random noise, squeezed JPGs and wrong pictures. All of these marks were made by the tests.

The drawing code of one real Windows program, [screen-watermark](https://github.com/yuyinw/screen-watermark), was also mixed into a picture of the test card at its own strength. The page found all three of its modes. The program itself was not run on Windows.

Real screenshots on a Mac: a clean screen came back clean, and a name drawn over the screen at 1% strength by `test/mark-my-mac.js` was found and readable.

**Not tested yet:** any commercial product, a real Windows desktop, Safari, Firefox, or a real remote desktop. If you can test one, please open an issue. Don't attach a screenshot that contains your own mark.

```
pip install playwright numpy pillow && playwright install chromium
python3 test/test_page.py
```

To see it find a mark on a real Mac screen, draw a harmless one for three minutes, then use the page as usual:

```
osascript -l JavaScript test/mark-my-mac.js
```

MIT licence.
