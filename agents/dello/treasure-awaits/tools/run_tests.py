# Runs the module and its checks for real, outside Roblox: python tools/run_tests.py
# Engine: the LuaJIT that came with OBS on this computer (nothing installed). The files are written in the part of Luau that plain Lua also understands, so they run here unchanged.
# Not covered here: Roblox itself, and Luau's own strictness. table.freeze here only remembers what is frozen; in Roblox it really locks.
import ctypes,os,sys
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L=ctypes.CDLL(os.environ.get('LUA51') or r'C:\Program Files\obs-studio\bin\64bit\lua51.dll'); L.luaL_newstate.restype=ctypes.c_void_p; L.lua_tolstring.restype=ctypes.c_char_p; S=ctypes.c_void_p(L.luaL_newstate()); L.luaL_openlibs(S)
BOOT=r'''
local frozen = setmetatable({}, { __mode = "k" })
table.freeze = function(t) assert(type(t) == "table") frozen[t] = true return t end
table.isfrozen = function(t) return frozen[t] == true end
local ROOT = ...
local function node(name, parent, path)
  local n = { Name = name, Parent = parent, _path = path }
  function n:WaitForChild(k) return assert(rawget(self, k), "no child " .. k) end
  return n
end
local cache = {}
function require(n)
  if cache[n] ~= nil then return cache[n] end
  local f = assert(io.open(n._path, "rb")) local src = f:read("*a") f:close()
  local fn = assert(loadstring(src, "=" .. n._path:match("[^/]+$")))
  setfenv(fn, setmetatable({ script = n }, { __index = _G }))
  local r = fn() assert(r ~= nil, "a module must return something") cache[n] = r return r
end
local m = node("DevilFruits", nil, ROOT .. "/src/DevilFruits/init.luau")
m.Catalogue = node("Catalogue", m, ROOT .. "/src/DevilFruits/Catalogue.luau")
m.Live = node("Live", m, ROOT .. "/src/DevilFruits/Live.luau")
local spec = node("DevilFruitsSpec", nil, ROOT .. "/tests/DevilFruits.spec.luau")
local good, bad, notes = require(spec)(require(m))
local out = { good .. " good, " .. #bad .. " bad" }
for _, b in ipairs(bad) do out[#out + 1] = "BAD  " .. b end
for _, n in ipairs(notes or {}) do out[#out + 1] = "note " .. n end
-- the other set of names, by switching the one word
local L_ = require(m.Live) L_.NAMES = "source"
local D = require(m) out[#out + 1] = "with NAMES = source: " .. D.name("Flame-Flame") .. ", " .. D.name("Age-Age")
return table.concat(out, "\n")
'''
def run(code,arg):
    c=code.encode(); 
    if L.luaL_loadbuffer(S,c,len(c),b'boot'): return False,L.lua_tolstring(S,-1,None).decode('utf8','replace')
    L.lua_pushstring(S,arg.encode()); r=L.lua_pcall(S,1,1,0); return r==0,(L.lua_tolstring(S,-1,None) or b'').decode('utf8','replace')
ok,text=run(BOOT,H.replace('\\','/')); print(text); sys.exit(0 if ok and ', 0 bad' in text else 1)
