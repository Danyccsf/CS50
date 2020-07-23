--[[
    GD50
    Legend of Zelda

    Author: Colton Ogden
    cogden@cs50.harvard.edu
]]

PlayerWalkState = Class{__includes = EntityWalkState}

function PlayerWalkState:init(player, dungeon)
    self.entity = player
    self.dungeon = dungeon

    -- render offset for spaced character sprite
    self.entity.offsetY = 5
    self.entity.offsetX = 0
end

function PlayerWalkState:enter(params)                                                  --* add enter function with params table for pots
    params = params or {}
    self.pot = params.pot
end

function PlayerWalkState:update(dt)
    local animation                                                                     --* add a animation table when there is a pot
    if self.pot then                                
        animation = "pot-"                          
    else
        animation = ""
    end

    if love.keyboard.isDown('left') then
        self.entity.direction = 'left'
        self.entity:changeAnimation(animation .. 'walk-left')                           --* pot animation to walk-left
    elseif love.keyboard.isDown('right') then
        self.entity.direction = 'right'
        self.entity:changeAnimation(animation .. 'walk-right')                          --* pot animation to walk-right
    elseif love.keyboard.isDown('up') then
        self.entity.direction = 'up'
        self.entity:changeAnimation(animation .. 'walk-up')                             --* pot animation to walk-up
    elseif love.keyboard.isDown('down') then
        self.entity.direction = 'down'
        self.entity:changeAnimation(animation .. 'walk-down')                           --* pot animation to walk-down
    else
        self.entity:changeState('idle', { pot = self.pot })                             --* pot animation to walk-left
    end

    if love.keyboard.wasPressed('space') and not self.pot then                       --* swing sword only when the player is not carrying a pot 
        self.entity:changeState('swing-sword')
    end

                                                                                        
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
                hitY = hitXY - 2
            else
                hitY = hitXY + 2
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
                                                                            
                                                                                        --* perform base collision detection against walls  
    EntityWalkState.walk(self, dt, self.dungeon.currentRoom.objects)                    --* pass pot object in walk state
                                                                            
                                                                                        --* This logic moves a pot                                                           
    if self.pot then
        self.pot.x = self.entity.x
        self.pot.y = self.entity.y + self.entity.height - self.pot.height               --* It secures to move a pot over the player
    -- if we bumped something when checking collision, check any object collisions
    elseif self.bumped then                         --* replaced: if self.bumped then 
        if self.entity.direction == 'left' then
            
            -- temporarily adjust position
            self.entity.x = self.entity.x - PLAYER_WALK_SPEED * dt
            
            for k, doorway in pairs(self.dungeon.currentRoom.doorways) do
                if self.entity:collides(doorway) and doorway.open then

                    -- shift entity to center of door to avoid phasing through wall
                    self.entity.y = doorway.y + 4
                    Event.dispatch('shift-left')
                end
            end

            -- readjust
            self.entity.x = self.entity.x + PLAYER_WALK_SPEED * dt
        elseif self.entity.direction == 'right' then
            
            -- temporarily adjust position
            self.entity.x = self.entity.x + PLAYER_WALK_SPEED * dt
            
            for k, doorway in pairs(self.dungeon.currentRoom.doorways) do
                if self.entity:collides(doorway) and doorway.open then

                    -- shift entity to center of door to avoid phasing through wall
                    self.entity.y = doorway.y + 4
                    Event.dispatch('shift-right')
                end
            end

            -- readjust
            self.entity.x = self.entity.x - PLAYER_WALK_SPEED * dt
        elseif self.entity.direction == 'up' then
            
            -- temporarily adjust position
            self.entity.y = self.entity.y - PLAYER_WALK_SPEED * dt
            
            for k, doorway in pairs(self.dungeon.currentRoom.doorways) do
                if self.entity:collides(doorway) and doorway.open then

                    -- shift entity to center of door to avoid phasing through wall
                    self.entity.x = doorway.x + 8
                    Event.dispatch('shift-up')
                end
            end

            -- readjust
            self.entity.y = self.entity.y + PLAYER_WALK_SPEED * dt
        else
            
            -- temporarily adjust position
            self.entity.y = self.entity.y + PLAYER_WALK_SPEED * dt
            
            for k, doorway in pairs(self.dungeon.currentRoom.doorways) do
                if self.entity:collides(doorway) and doorway.open then

                    -- shift entity to center of door to avoid phasing through wall
                    self.entity.x = doorway.x + 8
                    Event.dispatch('shift-down')
                end
            end

            -- readjust
            self.entity.y = self.entity.y - PLAYER_WALK_SPEED * dt
        end
    end
end

function PlayerWalkState:render()                                                       --* This function is for rendering a pot
    EntityWalkState.render(self)

    if self.pot then
        self.pot:render(0, 0)
    end
end