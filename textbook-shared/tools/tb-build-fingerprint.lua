-- tb-build-fingerprint.lua  (shared)
-- Defines \PBfingerprint (6 hex characters) and \PBbuildstamp (build date and time).
-- The fingerprint is an MD5 of every .tex file under the book folder, in sorted order,
-- so it changes whenever any source changes, and only then.
local files = {}
local function walk(dir)
  for name in lfs.dir(dir) do
    if name ~= "." and name ~= ".." and not name:match("^build") then
      local path = dir == "." and name or (dir .. "/" .. name)
      local mode = lfs.attributes(path, "mode")
      if mode == "directory" then walk(path)
      elseif mode == "file" and name:match("%.tex$") then files[#files + 1] = path end
    end
  end
end
walk(".")
table.sort(files)
local parts = {}
for _, p in ipairs(files) do
  local f = io.open(p, "rb")
  if f then parts[#parts + 1] = p .. "\0" .. f:read("*a"); f:close() end
end
local fp = string.upper(string.sub(md5.sumhexa(table.concat(parts, "\0")), 1, 6))
local stamp = os.date("%Y-%m-%d %H:%M")
tex.sprint("\\gdef\\PBfingerprint{" .. fp .. "}\\gdef\\PBbuildstamp{" .. stamp .. "}")
