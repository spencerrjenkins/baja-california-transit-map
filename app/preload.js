// Minimal, sandboxed preload: exposes the platform name and one action
// (open the bundled paper in the system PDF viewer) to the page.
const { contextBridge, ipcRenderer } = require('electron');
contextBridge.exposeInMainWorld('atlasHost', {
  platform: process.platform,
  electron: true,
  openPaper: () => ipcRenderer.invoke('open-paper'),
});
