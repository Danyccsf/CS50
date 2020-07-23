--[[
    GD50
    Legend of Zelda

    Author: Colton Ogden
    cogden@cs50.harvard.edu
]]

GameObject = Class{}

function GameObject:init(def, x, y)
    -- string identifying this object type
    self.type = def.type

    self.texture = def.texture
    self.frame = def.frame or 1

    -- whether it acts as an obstacle or not
    self.solid = def.solid

    self.consumable = def.consumable                                --* add a consumable variable for heart

    self.defaultState = def.defaultState
    self.state = self.defaultState
    self.states = def.states

    -- dimensions
    self.x = x
    self.y = y
    self.v = 0                                                      --* initialize the v vertical speed for projectiles
    self.width = def.width
    self.height = def.height

    self.scale = def.scale or 1                                     --* add the scale variable to the objects

    -- default empty collision callback
    self.onCollide = function() end
end

function GameObject:update(dt)

end
                                                                    --* pass the scale and v variables for rendering
function GameObject:render(adjacentOffsetX, adjacentOffsetY)
    love.graphics.draw(gTextures[self.texture], gFrames[self.texture][self.states[self.state].frame or self.frame],
        self.x + adjacentOffsetX, self.y + adjacentOffsetY - self.v, 0, self.scale, self.scale)                          
end