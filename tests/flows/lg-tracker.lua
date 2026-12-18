-- luacheck: read globals ActionStatus DevPerfDB GetTime
if ActionStatus then
	ActionStatus:UnregisterAllEvents()
	ActionStatus:Hide()
end
-- tracker-flow.lua: log in with Questie's quest list long under the tracker; the Ledger section keeps its place.
-- The shared column setting stayUnder keeps the column under a long quest list and lays sections out in the room left,
-- which can be a few units: the host then hides a section whose block does not fit. This flow runs with it off, so the
-- column moves beside the list, and puts the saved value back when the client logs out.
local host = _G.ForeverTrackerHost
local stayUnder = host.GetStayUnder()
host.SetStayUnder(false)
local restore = CreateFrame("Frame")
restore:RegisterEvent("PLAYER_LOGOUT")
restore:SetScript("OnEvent", function()
	host.SetStayUnder(stayUnder)
end)
SlashCmdList.DEVPERF("events reset")
local events = DevPerfDB.sessions[#DevPerfDB.sessions].events
if events.off then
	error("expected the DevPerf event split on, it is " .. events.off)
end
local started = GetTime()
return function()
	local section = _G.LedgerForeverObjectiveTracker
	local waited = GetTime() - started
	if not (section and section:IsVisible() and section:GetHeight() > 0) then
		if waited > 10 then
			error("expected the Ledger section drawn in the tracker column within 10 s of login, it is hidden")
		end
		return false
	end
	-- Cost: no tick of Ledger over one frame during the flow.
	for _, spike in ipairs(events.spikes) do
		if spike.addon == "LedgerForever" then
			error(("%s spent %.1f ms in one tick"):format(spike.addon, spike.ms))
		end
	end
	return waited > 2
end
