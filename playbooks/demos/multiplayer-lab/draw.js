export function draw(canvas, view) {
  const g = canvas.getContext('2d'), W = canvas.width, H = canvas.height;
  g.fillStyle = view.watch ? '#5a1f1f' : '#1d3b30'; g.fillRect(0, 0, W, H);
  g.fillStyle = '#f4d35e'; g.fillRect(0, 34, W, 4);
  g.fillStyle = '#fff'; g.font = '15px system-ui'; g.textAlign = 'left';
  g.fillText(view.status === 'watching' ? 'Watching' : view.startsIn > 0 ? 'Get ready' : view.startsIn == null ? 'Finding players' : view.watch ? 'STOP' : 'GO', 10, 22);
  g.textAlign = 'right'; g.fillText(view.status, W - 10, 22); g.textAlign = 'center';
  view.players.forEach((p, i) => {
    const x = (i + 1) * W / (view.players.length + 1), y = H - 30 - (p.x / 1000) * (H - 80);
    g.fillStyle = p.status === 'caught' ? '#999' : p.me ? '#4cc9f0' : '#ff8c42';
    g.beginPath(); g.arc(x, y, 13, 0, 7); g.fill();
    g.fillStyle = '#fff'; g.fillText(p.me ? 'you' : view.players.length > 2 ? p.id.slice(0, 4) : 'friend', x, y + 28);
  });
}
