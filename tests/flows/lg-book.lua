-- luacheck: read globals ActionStatus DevPerfDB GetTime
if ActionStatus then
	ActionStatus:UnregisterAllEvents()
	ActionStatus:Hide()
end
-- book-flow.lua: type /ledger; the book opens with today's orders and the new ledger icon in its portrait.
SlashCmdList.DEVPERF("events reset")
local events = DevPerfDB.sessions[#DevPerfDB.sessions].events
if events.off then
	error("expected the DevPerf event split on, it is " .. events.off)
end
SlashCmdList.LEDGERFOREVER("")
local started = GetTime()
return function()
	local book = _G.LedgerForeverFrame
	if not (book and book:IsVisible()) then
		error("expected /ledger to open LedgerForeverFrame, it is not shown")
	end
	for _, spike in ipairs(events.spikes) do
		if spike.addon == "LedgerForever" then
			error(("%s spent %.1f ms in one tick"):format(spike.addon, spike.ms))
		end
	end
	return GetTime() - started > 6
end
