-- Run from the repository root: luajit tests/questie_source_spec.lua
-- The QuestieDB read's lifecycle: Questie's ready callback and the fallback timer race, and only the first starts the
-- read; absent, pending and ready are told once.
local Env = dofile("tests/ledger_env.lua")
local checks = 0
local function check(condition, label)
	checks = checks + 1
	assert(condition, label)
end

local timers, readyCallback = {}, nil
_G.C_Timer = {
	After = function(seconds, fn)
		timers[#timers + 1] = { seconds = seconds, fn = fn }
	end,
}
_G.debugprofilestop = function()
	return 0
end
_G.bit = {
	band = function()
		return 0
	end,
}
_G.C_AddOns = {
	GetAddOnMetadata = function()
		return "Forever"
	end,
}
_G.Questie = { API = {
	RegisterOnReady = function(fn)
		readyCallback = fn
	end,
} }

local function Run()
	local due = timers
	timers = {}
	for _, timer in ipairs(due) do
		timer.fn()
	end
end

-- A library whose zone tables can't be read: the read is absent. `how` is how QuestieDB is offered: "get" through
-- GetLibQuestieDB (the default), "global" as a QuestieDB from before contract 6 has it.
local asked
local function Setup(library, how)
	timers, readyCallback, asked = {}, nil, nil
	_G.GetLibQuestieDB, _G.LibQuestieDB = nil, nil
	if how == "global" then
		_G.LibQuestieDB = library
	else
		_G.GetLibQuestieDB = function(contract, name)
			asked = { contract, name }
			return library
		end
	end
	local ns = Env.namespace()
	Env.load(ns, { "Logic/Client.lua", "Logic/QuestieSource.lua" })
	local told = 0
	ns.QuestieSource.onReady = function()
		told = told + 1
	end
	return ns.QuestieSource, function()
		return told
	end
end

-- The fallback fires first, then Questie reports ready: one announcement, no second read.
local source, told = Setup(nil)
source.Start()
check(source.State() == "pending" and told() == 0, "pending, not absent, before Questie is ready or the wait is over")
Run()
check(told() == 1 and source.State() == "absent", "the fallback goes ahead without Questie")
readyCallback()
check(told() == 1, "a late ready does not announce again")

-- Ready first: the fallback does nothing.
source, told = Setup(nil)
source.Start()
readyCallback()
check(told() == 1, "ready starts the read")
Run()
check(told() == 1, "the fallback after ready does nothing")
source.Start()
check(told() == 1, "starting twice does nothing")

-- A readable library: pending, then ready after the slices, never read twice.
local reads = 0
local quests = { 10, 11, 12 }
local zoneChunk = "return { [1] = 100 }"
local library = {
	Quest = {
		GetAllIds = function()
			reads = reads + 1
			return quests
		end,
		GetAll = function()
			return { 0, 0, 100, nil, nil, nil, nil, 0, 0 }
		end,
	},
	Support = {
		Get = function()
			return {
				private = {
					areaIdToUiMapId = zoneChunk,
					areaIdToUiMapIdOverride = "return {}",
					subZoneToParentZone = "return {}",
				},
			}
		end,
	},
}
source, told = Setup(library)
source.Start()
readyCallback()
check(source.State() == "pending", "the catalogue is pending while read")
readyCallback()
Run()
Run()
check(source.State() == "ready" and told() == 1 and reads == 1, "read once, announced once")
check(asked and asked[1] == 6 and asked[2] == "LedgerForever", "asks for contract 6 under the addon name")

-- A QuestieDB without GetLibQuestieDB is read through its global; a refused contract (nil) reads as absent.
-- Neither raises.
local function Absent(how)
	local offered = library
	if how == "refused" then
		offered, how = nil, "get"
	end
	local absent, absentTold = Setup(offered, how)
	if how == "none" then
		_G.GetLibQuestieDB, _G.LibQuestieDB = nil, nil
	end
	absent.Start()
	readyCallback()
	Run()
	Run()
	return absent.State(), absentTold()
end
local state, count = Absent("global")
check(state == "ready" and count == 1, "a QuestieDB without GetLibQuestieDB is read through the global")
state, count = Absent("refused")
check(state == "absent" and count == 1, "a refused contract degrades to absent without error")
state, count = Absent("none")
check(state == "absent" and count == 1, "no QuestieDB at all degrades to absent without error")

print(("questie_source_spec: %d checks"):format(checks))
