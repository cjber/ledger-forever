---@meta

-- The part of QuestieDB's public API (the library GetLibQuestieDB returns, contract 6) that Client.lua and QuestieSource.lua read,
-- written from its documented surface. QuestieDB is optional and has no licence, so nothing of its own types is copied.

-- An entity reader: the library's Quest.
---@class LedgerQuestieEntity
---@field GetAllIds fun(): integer[]
---@field GetAll fun(id: integer, keys: string[]): table? the fields in `keys` order, with `n`; nil for an unknown ID

---@class LedgerQuestieDB
---@field Enum? {raceMaskById: table<integer, integer>} a race's number -> its bit in a quest's requiredRaces
---@field Quest LedgerQuestieEntity
---@field Support {Get: fun(module: string): table?} Get("ZoneDB"): its zone tables, some as Lua source

-- Nil when QuestieDB refuses the contract. Absent on a QuestieDB from before contract 6, which has the global instead.
---@type (fun(contract: integer, addonName: string): LedgerQuestieDB?)?
GetLibQuestieDB = nil
