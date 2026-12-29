-- Read by the shared class (core/tb-meta.tex) for the build line on the copyright page.
-- The fingerprint is the first 6 hex digits of an MD5 of every .tex file under the folders below, read in
-- a fixed order, so it is the same on every pass of a build and changes only when a source changes.
-- Add a folder here if the book gets a new one with sources in it.
local files = {}
local function scan(dir)
  for f in lfs.dir(dir) do
    if f ~= "." and f ~= ".." then
      local p = dir .. "/" .. f
      local a = lfs.attributes(p)
      if a and a.mode == "directory" then scan(p)
      elseif f:match("%.tex$") then table.insert(files, p) end
    end
  end
end
for _, d in ipairs({"chapters", "frontmatter", "backmatter", "book"}) do
  if lfs.attributes(d, "mode") == "directory" then scan(d) end
end
table.sort(files)
local all = {}
for _, p in ipairs(files) do
  local h = io.open(p, "rb"); all[#all + 1] = p .. h:read("*a"); h:close()
end
token.set_macro("PBfingerprint", md5.sumhexa(table.concat(all)):sub(1, 6), "global")
token.set_macro("PBbuildstamp", os.date("%d %B %Y, %H:%M"), "global")
