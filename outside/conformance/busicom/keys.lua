-- Outside the seal. Runs inside MAME, beside its Busicom 141-PF.
--
-- It presses the calculator's keys and copies down what the printer printed.
-- It reads the paper through MAME's saved-state window, so MAME is not edited.
--
--   BUSICOM_KEYS    key names separated by commas, as MAME names them
--   BUSICOM_PAPER   file to write: one paper line per row, top first,
--                   seventeen numbers a row, as MAME's printer holds them

local machine = manager.machine
local ROWS, COLUMNS = 11, 17
local HOLD, RELEASE = 0.5, 0.5        -- emulated seconds a key is down, then up
local QUIET_KEY, QUIET_END = 3.0, 15.0 -- emulated seconds of still paper to wait for

local function key(name)
	for _, port in pairs(machine.ioport.ports) do
		for field_name, field in pairs(port.fields) do
			if field_name == name then
				return field
			end
		end
	end
	error("the calculator has no key named " .. name)
end

local paper_item
for name, index in pairs(machine.devices[":"].items) do
	if name:match("m_printer_line$") then
		paper_item = emu.item(index)
	end
end
if not paper_item then
	error("cannot find the printer's paper in MAME's saved state")
end

local function paper()
	return paper_item:read_block(0, ROWS * COLUMNS)
end

local function wait_for_still_paper(quiet)
	local last, still = paper(), 0
	while still < quiet do
		emu.wait(0.25)
		local now = paper()
		if now == last then
			still = still + 0.25
		else
			last, still = now, 0
		end
	end
end

emu.wait(2.0)
for name in os.getenv("BUSICOM_KEYS"):gmatch("[^,]+") do
	local field = key(name)
	field:set_value(1)
	emu.wait(HOLD)
	field:clear_value()
	emu.wait(RELEASE)
	wait_for_still_paper(QUIET_KEY)
end
wait_for_still_paper(QUIET_END)

local out = assert(io.open(os.getenv("BUSICOM_PAPER"), "w"))
local sheet = paper()
for row = 0, ROWS - 1 do
	local cells = {}
	for column = 1, COLUMNS do
		cells[column] = sheet:byte(row * COLUMNS + column)
	end
	out:write(table.concat(cells, " "), "\n")
end
out:close()
machine:exit()
