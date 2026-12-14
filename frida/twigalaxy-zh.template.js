// TWIGalaxyZH — Frida 版实时汉化（无需编译，先看效果用）
// 用法（越狱机）：frida -U -f com.atebits.Tweetie2 -l twigalaxy-zh.js --no-pause
// 需要 frida-server 在设备上运行。词表与 deb 版同源（tools/mk_table.py）。
const TABLE = __TABLE__;

function hasCJK(s) {
  for (const ch of s) {
    const c = ch.codePointAt(0);
    if (c >= 0x4E00 && c <= 0x9FFF) return true;
  }
  return false;
}

function zh(s) {
  if (typeof s !== 'string' || !s) return s;
  if (hasCJK(s)) return s;
  if (TABLE[s] !== undefined) return TABLE[s];
  const t = s.trim();
  if (t !== s && TABLE[t] !== undefined) return TABLE[t];
  const rules = [
    ['Language set to ', '语言已切换为 '],
    ['Changed to ', '已切换为 '],
    ['Restart the app to apply', '重启应用后生效'],
    ['Downloading video', '正在下载视频'],
  ];
  for (const [a, b] of rules) {
    if (s.startsWith(a)) return b + s.slice(a.length);
  }
  return s;
}

if (!ObjC.available) {
  console.log('不是 Objective-C 运行时');
} else {
  const hook = (cls, sel, idx) => {
    try {
      const m = ObjC.classes[cls][sel];
      if (!m) return;
      Interceptor.attach(m.implementation, {
        onEnter(args) {
          try {
            const s = new ObjC.Object(args[idx]);
            if (s && s.isKindOfClass_(ObjC.classes.NSString)) {
              const now = s.toString();
              const cn = zh(now);
              if (cn !== now) args[idx] = ObjC.classes.NSString.stringWithString_(cn);
            }
          } catch (e) {}
        },
      });
      console.log('[+] hooked', cls, sel);
    } catch (e) {
      console.log('[-]', cls, sel, e.message);
    }
  };
  hook('UILabel', '- setText:', 2);
  hook('UILabel', '- setAttributedText:', 2);
  hook('UIButton', '- setTitle:forState:', 2);
  hook('UINavigationItem', '- setTitle:', 2);
  hook('UIBarButtonItem', '- setTitle:', 2);
  hook('UITextField', '- setPlaceholder:', 2);
  hook('UIAlertController', '- setTitle:', 2);
  hook('UIAlertController', '- setMessage:', 2);
  console.log('TWIGalaxyZH frida ready');
}
