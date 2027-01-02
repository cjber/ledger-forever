-- luacheck: read globals scenario ADDON
-- The player's day in Ledger: /ledger opens the book with today's orders, the same orders sit in the tracker, exploring
-- a zone's areas stamps it and raises the rank, and reaching the next level completes the level order with a toast.
-- Walked with the gamepad interface off and on.

local function drawn(frame, text)
	for _, region in ipairs({ frame:GetRegions() }) do
		if region.GetText and (region:GetText() or ""):find(text, 1, true) then
			return true
		end
	end
	for _, child in ipairs({ frame:GetChildren() }) do
		if child:IsShown() and drawn(child, text) then
			return true
		end
	end
	return false
end

for _, gamepad in ipairs({ false, true }) do
	scenario(
		"/ledger opens the orders, a stamp and a level raise the rank and complete orders, gamepad "
			.. (gamepad and "on" or "off"),
		function(sim)
			dofile("tests/sim/forever_core.lua").install(sim)
			sim.world.player.level = 10
			sim:login()
			sim:setGamepad(gamepad)
			local G = sim.G
			local ns
			for _, entry in ipairs(sim.loader.addons) do
				if entry.name == "LedgerForever" then
					ns = entry.ns
				end
			end
			assert(ns, "Ledger Forever's namespace loaded")

			-- The zone for the level with the fewest areas, so exploring it all is one short list.
			local zone, areas
			for _, id in ipairs(ns.Zones.Ids()) do
				local lo, hi = ns.Zones.Range(id)
				local keys = ns.Zones.AreaKeys(id)
				local count = 0
				for _ in pairs(keys) do
					count = count + 1
				end
				if lo and lo <= 10 and 10 <= hi and count > 0 and ns.Zones.Territory(id) ~= 4 then
					if not areas or count < areas.count then
						zone, areas = id, { count = count, keys = keys }
					end
				end
			end
			assert(zone, "a zone for level 10")
			sim.world.maps[zone] = { name = "Test Zone", parent = 947, mapType = 3 }
			local explored = {}
			G.C_MapExplorationInfo.GetExploredMapTextures = function(uiMapID)
				local list = {}
				if uiMapID == zone then
					for key in pairs(explored) do
						local x, y, w, h = key:match("^(%d+):(%d+):(%d+):(%d+)$")
						list[#list + 1] = {
							offsetX = tonumber(x),
							offsetY = tonumber(y),
							textureWidth = tonumber(w),
							textureHeight = tonumber(h),
						}
					end
				end
				return list
			end
			G.C_DateAndTime.GetSecondsUntilDailyReset = function()
				return 3600
			end

			-- A character logging in on a new day gets the day's orders.
			sim:event("PLAYER_ENTERING_WORLD", false, false)
			sim:advance(1)
			-- The tracker draws the orders from login alone, before anything opens the book.
			local tracker = assert(G.LedgerForeverObjectiveTracker, "the Ledger section of the tracker")
			assert(drawn(tracker, "Reach the next level"), "the tracker shows today's orders after login")
			sim:slash("/ledger")
			sim:advance(1)
			assert(ns.Book.IsShown(), "/ledger opens the book")
			local frame = assert(G.LedgerForeverFrame, "the book frame")
			assert(drawn(frame, "Today's orders"), "the book lists today's orders")
			assert(drawn(frame, "Reach the next level"), "one order is to reach the next level")
			assert(drawn(frame, "Level 11"), "and names the level")
			assert(drawn(frame, "Wanderer I"), "a new character is the first rank")

			ns.Tracker.SetShown(false)
			sim:advance(1)
			assert(not tracker:IsShown(), "stopping tracking hides the entire Ledger section")
			ns.Tracker.SetShown(true)
			sim:advance(1)
			assert(tracker:IsShown() and drawn(tracker, "Reach the next level"), "orders return")

			-- Exploring every area of a zone stamps it: its marks raise the rank.
			for key in pairs(areas.keys) do
				explored[key] = true
			end
			sim:event("MAP_EXPLORATION_UPDATED")
			sim:advance(1)
			assert(ns.Ledger.StampCount() == 1, "exploring every area of a zone stamps it")
			assert(drawn(frame, "Wanderer II"), "the stamp's marks raise the rank")
			assert(drawn(frame, "Test Zone"), "the book lists the stamped zone")

			-- Reaching the next level completes the order.
			sim.world.player.level = 11
			sim:event("PLAYER_LEVEL_UP", 11)
			sim:advance(1)
			local rows = ns.Ledger.OrderRows()
			local done = false
			for _, row in ipairs(rows) do
				if row.name == "Reach the next level" then
					done = row.done
				end
			end
			assert(done, "reaching the next level completes its order")
			assert(drawn(frame, "Today's orders"), "the book still shows the orders")
			local toast = G.LedgerForeverToastAnchor.alertFrameSubSystems[1]
			assert(toast and toast:GetNumVisibleAlerts() > 0, "an order or rank change shows a toast")
			sim:expectNoErrors()
		end
	)
end
