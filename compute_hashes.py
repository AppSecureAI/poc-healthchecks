import hashlib

v1 = ('alice@example.org' + 'test-secret').encode()
print('em/pw alice sha256:', hashlib.sha256(v1).hexdigest())

v2 = ('+123456789' + 'test-secret').encode()
print('signal sha256:', hashlib.sha256(v2).hexdigest())

v3 = ('123' + 'test-secret').encode()
print('pushover sha256:', hashlib.sha256(v3).hexdigest())

v4 = 'https://example.org-foo-test-secret'.encode()
print('ntfy sha256:', hashlib.sha256(v4).hexdigest())
