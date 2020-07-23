--[[
    GD50
    Legend of Zelda

    Author: Colton Ogden
    cogden@cs50.harvard.edu
]]

PlayerIdleState = Class{__includes = EntityIdleState}

function PlayerIdleState:init(player, dungeon)                                          --* pass player and dungeon as a params 
    EntityIdleState.init(self, player)
    self.dungeon = dungeon
end

function PlayerIdleState:enter(params)
    -- render offset for spaced character sprite
    self.entity.offsetY = 5
    self.entity.offsetX = 0

    params = params or { }                                                              --* this added a pot table
    self.pot = params.pot

    if self.pot then                                                                    --* if there is a table then set pot-idle animaion
        self.entity:changeAnimation('pot-idle-' .. self.entity.direction)   
    end
end

function PlayerIdleState:update(dt)
    EntityIdleState.update(self, dt)
end

function PlayerIdleState:update(dt)
    if love.keyboard.isDown('left') or love.keyboard.isDown('right') 
        or love.keyboard.isDown('up') or love.keyboard.isDown('down') then
        self.entity:changeState('walk', { pot = self.pot })                             --* change to walk state passing the pot object
    end

    if love.keyboard.wasPressed('space') and not self.pot then                          --* swing sword only if the player is not carrying a pot
        self.entity:changeState('swing-sword')
    end
                                                                                        --* this code is added until line 83    
                                                                                         
    if love.keyboard.wasPressed('enter') or love.keyboard.wasPressed('return') then     --* This logic is for interact with a pot
        if self.pot then
            
            self.entity:changeState('pot-throw', { pot = self.pot })                    --* Enables the throw pot state
        else
            
            local hitX = self.entity.x                                                  --* store x entity position for hit a pot
	        local hitY = self.entity.y                                                  --* store y entity position for hit a pot

            
            local direction = self.entity.direction                                     --* this logic builds a hitbox for grabing a pot
            if direction == 'left' then
                hitX = hitX - 2
            elseif direction == 'right' then
		        hitX = hitX + 2
	        elseif direction == 'up' then
		        hitY = hitY - 2
	        else
		        hitY = hitY + 2
	        end

	        local hitbox = Hitbox(hitX, hitY, self.entity.width, self.entity.height)    --* store the hitbox in a local variable
	        local objects = self.dungeon.currentRoom.objects                            --* store the ojects en a local variable

	        for i = #objects, 1, -1 do                                                  --* this loop checks if the pot collide with player
		        local object = objects[i]
		        if object.type == 'pot' and hitbox:collides(object) then
		            table.remove(objects, i)                                            --* remove the pot from its position
		            self.entity:changeState('pot-lift', { pot = object })               --* change to lift state passing the pot object
		            return
		        end
	        end
	    end
    end
end

function PlayerIdleState:render()                                                       --* This function is for rendering a pot
    EntityIdleState.render(self)

    if self.pot then
 	self.pot:render(0, 0)
    end
end