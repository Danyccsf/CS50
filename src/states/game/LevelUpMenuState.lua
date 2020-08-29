--[[
    GD50
    Pokemon

    Author: Colton Ogden
    cogden@cs50.harvard.edu
]]

LevelUpMenuState = Class{__includes = BaseState}

function LevelUpMenuState:init(def)
    self.statsMenu = Menu {
        x = 107, 
        y = 33,
        width =  170,
        height = 150,
        items = def.levelUpStats,
        cursor = false                  --* Flag to enable a cursor of menu
    }
    
    self.onClose = def.onClose
end

function LevelUpMenuState:update(dt)
    self.statsMenu:update(dt)

    if love.keyboard.wasPressed('enter') or love.keyboard.wasPressed('return') then
        gStateStack:pop()
        self:onClose()
    end
end

function LevelUpMenuState:render()
    self.statsMenu:render()
end