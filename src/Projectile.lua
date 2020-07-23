--[[
    GD50
    Legend of Zelda

    Author: Colton Ogden
    cogden@cs50.harvard.edu
]]

Projectile = Class{}

function Projectile:init(object, dx, dy)                                                    --* Pass projectile object and its speed variables
    self.object = object
    self.dx = dx
    self.dy = dy

    self.collided = false
    self.collidedVertical = function() return false end
    self.collidedHorizontal = function() return false end

                                                                                    
    if dx < 0 then                                                                          --* Horizontal projectile movement
        self.collidedHorizontal = function()
            return self.object.x <= MAP_RENDER_OFFSET_X                                     --* collision with left limit of projectile movement 
        end
    elseif dx > 0 then
        self.collidedHorizontal = function()
            return self.object.x + self.object.width >= VIRTUAL_WIDTH - TILE_SIZE           --* collision with right limit of projectile movement 
        end
    end

                                                                                    
    if dy < 0 then                                                                          --* Vertical projectile movement
        self.collidedVertical = function()
            return self.object.y <= MAP_RENDER_OFFSET_Y                                     --* collision with top limit of projectile movement 
        end
    elseif dy > 0 then
        self.collidedVertical = function()
            local bottomEdge = VIRTUAL_HEIGHT - (VIRTUAL_HEIGHT - MAP_HEIGHT * TILE_SIZE) 
                + MAP_RENDER_OFFSET_Y
            
            return self.object.y + self.object.height >= bottomEdge                       --* collision with bottom limit of projectile movement 
        end
    end

end

function Projectile:update(dt)                                                              
    self.object.v = self.object.v - GRAVITY * dt                                            --* update the movement projectile over the player
    self.object.x = self.object.x - self.dx * dt                                            --* update the x position of projectile 
    self.object.y = self.object.y - self.dy * dt                                            --* update the y position of projectile 

    if self.object.v <= 0 or self:collidedVertical() or self:collidedHorizontal() then      
        self.collided = true
    end
end

function Projectile:getHitbox()                                                             --* render projectile hitbox        
    return Hitbox(self.object.x, self.object.y, self.object.width, self.object.height)
end

function Projectile:render(adjacentOffsetX, adjacentOffsetY)
    self.object:render(adjacentOffsetX, adjacentOffsetY)
end