// 다운로드 링크 서명 (HMAC-SHA256). pdf-request 와 files 가 함께 쓴다.
const enc = new TextEncoder();

async function key(secret) {
  return crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
}

function hex(buf) {
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

export async function sign(secret, file, exp) {
  return hex(await crypto.subtle.sign('HMAC', await key(secret), enc.encode(`${file}|${exp}`)));
}

export async function verify(secret, file, exp, sig) {
  if (!secret || !sig || !/^\d+$/.test(String(exp))) return false;
  if (Number(exp) < Math.floor(Date.now() / 1000)) return false;
  const expected = await sign(secret, file, exp);
  if (expected.length !== sig.length) return false;
  let diff = 0;
  for (let i = 0; i < expected.length; i++) diff |= expected.charCodeAt(i) ^ sig.charCodeAt(i);
  return diff === 0;
}
