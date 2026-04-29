# 🦕 Auto Dino PWA

**Watch an AI-powered dinosaur automatically play the classic endless runner!**

This is a modern Progressive Web App (PWA) version of the original Python Auto Dino game, fully runnable on **iOS**, Android, and desktop — no App Store needed.

## Files Included
- `index.html` — Complete self-contained game (HTML5 Canvas + JS)
- `manifest.json` — PWA manifest (name, icons, theme)
- `sw.js` — Service Worker for offline support

## How to Install as iOS App (PWA)

1. **Host the files** (free options):
   - GitHub Pages (easiest)
   - Netlify Drop (drag & drop)
   - Vercel
   - Any static host

2. **On iPhone / iPad**:
   - Open Safari and go to your hosted URL
   - Tap the **Share** button (square with arrow)
   - Scroll down and tap **"Add to Home Screen"**
   - Name it "Auto Dino" → Add

3. The game now appears as a **native app icon** on your home screen!
   - Opens in full-screen (no browser UI)
   - Works **completely offline** after first load
   - Fast launch

## How to Play
- The dinosaur plays **automatically** using smart AI
- It jumps at the perfect moment to avoid cacti 🌵 and birds 🦅
- Speed increases over time
- **Tap anywhere**, click, or press **SPACE** to manually jump (fun override!)
- Press **A** to toggle status message (easter egg)

## Features
- ✅ Smooth 60fps Canvas rendering
- ✅ Realistic physics & animations
- ✅ Auto-jump AI (adapts to obstacle type & height)
- ✅ Particle effects on jumps & landings
- ✅ Persistent high score (localStorage)
- ✅ Touch-optimized for iOS
- ✅ Offline capable (PWA)
- ✅ Installable on iOS, Android, Chrome, Edge, etc.
- ✅ Classic "Press Start 2P" retro font

## Technical Notes
- Built with pure HTML5 Canvas + vanilla JS (no frameworks)
- Service Worker caches everything for offline play
- Manifest uses SVG emoji icon (works great on iOS)
- Game logic ported & enhanced from the original Python version

## Original Python Version
The file `auto_dino_game.py` is still included — the console version that started it all!

---

Made with ❤️ for the dino that never dies.  
Run it anywhere. Play it everywhere. 🦕

**Pro tip**: Host it on GitHub Pages in under 2 minutes and send the link to friends!