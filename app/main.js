// Tijuana Transit Atlas - Electron entry point (macOS, Linux, Windows).
// The application is fully offline: every map layer, chart and document is
// bundled under web/. No network requests are made at run time.
const { app, BrowserWindow, Menu, shell, ipcMain } = require('electron');
const path = require('path');

function createWindow() {
  const win = new BrowserWindow({
    width: 1480,
    height: 940,
    minWidth: 1100,
    minHeight: 700,
    title: 'Tijuana Transit Atlas',
    backgroundColor: '#f7f6f2',
    webPreferences: {
      preload: path.join(__dirname, 'preload.js'),
      contextIsolation: true,
      nodeIntegration: false,
      sandbox: true,
      plugins: true, // built-in PDF viewer for the Paper tab
    },
  });
  win.loadFile(path.join(__dirname, 'web', 'index.html'));
  // Open external links (bibliography) in the system browser, never in-app.
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (/^https?:/.test(url)) shell.openExternal(url);
    return { action: 'deny' };
  });
  win.webContents.on('will-navigate', (e, url) => {
    if (/^https?:/.test(url)) { e.preventDefault(); shell.openExternal(url); }
  });
}

const template = [
  ...(process.platform === 'darwin' ? [{ role: 'appMenu' }] : []),
  { role: 'fileMenu' },
  { role: 'editMenu' },
  { role: 'viewMenu' },
  { role: 'windowMenu' },
];

// The paper is unpacked from the asar archive so the OS viewer can open it.
ipcMain.handle('open-paper', () => {
  const p = path.join(__dirname, 'web', 'paper.pdf').replace('app.asar' + path.sep, 'app.asar.unpacked' + path.sep);
  return shell.openPath(p);
});

app.whenReady().then(() => {
  Menu.setApplicationMenu(Menu.buildFromTemplate(template));
  createWindow();
  app.on('activate', () => { if (BrowserWindow.getAllWindows().length === 0) createWindow(); });
});
app.on('window-all-closed', () => { if (process.platform !== 'darwin') app.quit(); });
