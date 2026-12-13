-- 06_PANDOC_QUALITY_GATE.lua
-- Structural errors block acceptance; warnings require human/model review.
local errors, warnings = {}, {}
local last_header_level = nil

local function add_error(message)
  table.insert(errors, message)
end
local function add_warning(message)
  table.insert(warnings, message)
end

function Header(h)
  local title = pandoc.utils.stringify(h.content)
  if title:match("^%s*$") then
    add_error("Empty heading")
  end
  if last_header_level and h.level - last_header_level > 1 then
    add_error("Heading-level jump: " .. last_header_level .. " -> " .. h.level .. " at [" .. title .. "]")
  end
  last_header_level = h.level
end

function Link(l)
  if not l.target or l.target == "" then
    add_error("Empty link destination")
  end
end

function Image(i)
  if not i.src or i.src == "" then
    add_error("Empty image destination")
  end
end

function Para(p)
  if #p.content == 1 and p.content[1].t == "Strong" then
    add_warning("Strong-only paragraph; possible pseudo-heading: " .. pandoc.utils.stringify(p.content))
  end
end

function RawInline(r)
  add_warning("Raw inline content: " .. r.format)
end

function RawBlock(r)
  add_warning("Raw block content: " .. r.format)
end

function Pandoc(doc)
  for _, w in ipairs(warnings) do io.stderr:write("PANDOC QA WARNING: " .. w .. "\n") end
  for _, e in ipairs(errors) do io.stderr:write("PANDOC QA ERROR: " .. e .. "\n") end
  if #errors > 0 then error("Pandoc QA failed with " .. #errors .. " structural error(s)") end
  return doc
end
