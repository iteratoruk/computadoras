-- The room's hand on S2, the hand switch of sheet 3. Outside the seal.
--
-- The pinned MAME runs this beside the bench node. Once a frame it reads the
-- file s2 in the node's working folder. The harness writes there which way
-- the switch stands: "her machine" or "the line terminals". MAME is not
-- edited: this is its own scripting, and it moves one switch.
local stands = "her machine"
s2_watch = emu.add_machine_frame_notifier(function()
	local paper = io.open("s2", "r")
	if not paper then
		return
	end
	local asked = paper:read("l")
	paper:close()
	if asked and asked ~= stands then
		stands = asked
		local switch = manager.machine.ioport.ports[":S2"].fields["S2 to the line terminals"]
		switch:set_value(asked == "the line terminals" and 1 or 0)
	end
end)
