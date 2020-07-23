--[[
    GD50
    Legend of Zelda

    Author: Colton Ogden
    cogden@cs50.harvard.edu
]]

Room = Class{}

function Room:init(player)
    self.width = MAP_WIDTH
    self.height = MAP_HEIGHT

    self.tiles = {}
    self:generateWallsAndFloors()

    -- game objects in the room         
    self.objects = {}
    self:generateObjects()

                                                  
    self.projectiles = {}                                                   --* Add the projectiles table in the room

    -- entities in the room
    self.entities = {}
    self:generateEntities()

    -- doorways that lead to other dungeon rooms
    self.doorways = {}
    table.insert(self.doorways, Doorway('top', false, self))
    table.insert(self.doorways, Doorway('bottom', false, self))
    table.insert(self.doorways, Doorway('left', false, self))
    table.insert(self.doorways, Doorway('right', false, self))

    -- reference to player for collisions, etc.
    self.player = player

    -- used for centering the dungeon rendering
    self.renderOffsetX = MAP_RENDER_OFFSET_X
    self.renderOffsetY = MAP_RENDER_OFFSET_Y

    -- used for drawing when this room is the next room, adjacent to the active
    self.adjacentOffsetX = 0
    self.adjacentOffsetY = 0
end

--[[
    Randomly creates an assortment of enemies for the player to fight.
]]
function Room:generateEntities()
    local types = {'skeleton', 'slime', 'bat', 'ghost', 'spider'}
                                                                        
    for i = 1, 10 do                                                        --* This logic creates entities among 1 to 10
        local type = types[math.random(#types)]

        local entity = Entity {                                             --* Store the entity table in a local variable
            animations = ENTITY_DEFS[type].animations,
            walkSpeed = ENTITY_DEFS[type].walkSpeed or 20,

            -- ensure X and Y are within bounds of the map
            x = math.random(MAP_RENDER_OFFSET_X + TILE_SIZE,
                VIRTUAL_WIDTH - TILE_SIZE * 2 - 16),
            y = math.random(MAP_RENDER_OFFSET_Y + TILE_SIZE,
                VIRTUAL_HEIGHT - (VIRTUAL_HEIGHT - MAP_HEIGHT * TILE_SIZE) + MAP_RENDER_OFFSET_Y - TILE_SIZE - 16),
            
            width = 16,
            height = 16,

            health = 1
        }                                       
                                                                            --* entity.stateMachine replaces self.entities[i]
        entity.stateMachine = StateMachine {                                  
            ['walk'] = function() return EntityWalkState(entity, self.objects) end, 
            ['idle'] = function() return EntityIdleState(entity) end      
        }

        entity:changeState('walk')                                          --* entity replaces self.entities[i]
                                                                  
        local collides = false                                              --* This logic checks collides with a solid object                                      
        for j = 1, #self.objects do
            local obj = self.objects[j]

            if obj.solid then                                               
                local objHit = Hitbox(obj.x, obj.y, obj.width, obj.height)
                if (entity:collides(objHit)) then                           --* if the entity collides with a solid object then
                    collides = true
                    break                                                   --* break
                end
            end
        end

        if not collides then
            table.insert(self.entities, entity)                             --* otherwise generate the entity
        end
    end
end

--[[
    Randomly creates an assortment of obstacles for the player to navigate around.
]]
function Room:generateObjects()
    table.insert(self.objects, GameObject(
        GAME_OBJECT_DEFS['switch'],
        math.random(MAP_RENDER_OFFSET_X + TILE_SIZE,
                    VIRTUAL_WIDTH - TILE_SIZE * 2 - 16),
        math.random(MAP_RENDER_OFFSET_Y + TILE_SIZE,
                    VIRTUAL_HEIGHT - (VIRTUAL_HEIGHT - MAP_HEIGHT * TILE_SIZE) + MAP_RENDER_OFFSET_Y - TILE_SIZE - 16)
    ))

    -- get a reference to the switch
    local switch = self.objects[1]

    -- define a function for the switch that will open all doors in the room
    switch.onCollide = function()
        if switch.state == 'unpressed' then
            switch.state = 'pressed'
            
            -- open every door in the room if we press the switch
            for k, doorway in pairs(self.doorways) do
                doorway.open = true
            end

            gSounds['door']:play()
        end
    end

                                                
    for i = 1, 8 do                                                         --* This looping is for creating ramdomly pots among 1 to 8  
                                                    
        local pot = GameObject(
            GAME_OBJECT_DEFS['pot'],
            math.random(MAP_RENDER_OFFSET_X + TILE_SIZE, 
                        VIRTUAL_WIDTH - TILE_SIZE * 2 - 16),
            math.random(MAP_RENDER_OFFSET_Y + TILE_SIZE, 
                        VIRTUAL_HEIGHT - (VIRTUAL_HEIGHT - MAP_HEIGHT * TILE_SIZE) + MAP_RENDER_OFFSET_Y - TILE_SIZE - 16)
        )

                                                                            --* Iterates over every object to check if collides with created pots
        local collides = false                                              --* This Flag indicates initialize a local collides variable
        local hit = Hitbox(pot.x, pot.y, pot.width, pot.height)
        for j = 2, #self.objects do
            local pot2 = self.objects[j]
            local hit2 = Hitbox(pot2.x, pot2.y, pot2.width, pot2.height)
            if hit:collides(hit2) then                      
                collides = true
                break                                                       --* If pot collides then break
            end
        end

        if not collides then
            table.insert(self.objects, pot)                                 --* if there is not collides then create a pot
        end
    end

end

--[[
    Generates the walls and floors of the room, randomizing the various varieties
    of said tiles for visual variety.
]]
function Room:generateWallsAndFloors()
    for y = 1, self.height do
        table.insert(self.tiles, {})

        for x = 1, self.width do
            local id = TILE_EMPTY

            if x == 1 and y == 1 then
                id = TILE_TOP_LEFT_CORNER
            elseif x == 1 and y == self.height then
                id = TILE_BOTTOM_LEFT_CORNER
            elseif x == self.width and y == 1 then
                id = TILE_TOP_RIGHT_CORNER
            elseif x == self.width and y == self.height then
                id = TILE_BOTTOM_RIGHT_CORNER
            
            -- random left-hand walls, right walls, top, bottom, and floors
            elseif x == 1 then
                id = TILE_LEFT_WALLS[math.random(#TILE_LEFT_WALLS)]
            elseif x == self.width then
                id = TILE_RIGHT_WALLS[math.random(#TILE_RIGHT_WALLS)]
            elseif y == 1 then
                id = TILE_TOP_WALLS[math.random(#TILE_TOP_WALLS)]
            elseif y == self.height then
                id = TILE_BOTTOM_WALLS[math.random(#TILE_BOTTOM_WALLS)]
            else
                id = TILE_FLOORS[math.random(#TILE_FLOORS)]
            end
            
            table.insert(self.tiles[y], {
                id = id
            })
        end
    end
end

function Room:update(dt)
    -- don't update anything if we are sliding to another room (we have offsets)
    if self.adjacentOffsetX ~= 0 or self.adjacentOffsetY ~= 0 then return end

                                                                           
    for i = #self.projectiles, 1, -1 do                                     --* This loop updates the projectiles
        local projectile = self.projectiles[i]
        projectile:update(dt)

        if projectile.collided then                                         --* if the projectiles collides then 
            gSounds['remove']:play()                                         --* play a remove sound
            table.remove(self.projectiles, i)                               --* remove projectiles from the game
        end
    end

    self.player:update(dt)

    for i = #self.entities, 1, -1 do
        local entity = self.entities[i]

        entity:processAI({room = self}, dt)                                 --* this logic is used in case entity healt > 0
        entity:update(dt)                                                   

                                                                           
        if entity.health <= 0 then                                          --* If health is <= 0, this logic removes entity from the table 
                                                                             
            if math.random(3) == 1 then                                     --* give a chance 3 to 1 to spawn a heart  
                local heart = GameObject(GAME_OBJECT_DEFS['heart'], 0, 0)   --* store the heart in a local variable
                                                                            
                heart.x = entity.x + (entity.width - heart.width) / 2       --* set the x position of heart in the x position where entity was
                heart.y = entity.y + (entity.height - heart.height) / 2     --* set the y position of heart in the y position where entity was

                heart.onCollide = function()                                --* when the player collects a heart
                    self.player:heal(2)                                     --* give a player 2 points of heal
                    gSounds['heart-pickup']:play()                             --* play a sound when the player pick up a heart
                end

                table.insert(self.objects, heart)                           --* insert heart in the table of objects
            end

            table.remove(self.entities, i)                                  --* remove the entity when it losses its health 
        else                                                                
            -- collision between the player and entities in the room
            if self.player:collides(entity) and not self.player.invulnerable then      
                gSounds['hit-player']:play()
                self.player:damage(1)
                self.player:goInvulnerable(1.5)

                if self.player.health == 0 then
                    gStateMachine:change('game-over')
                end                                             
            end

                                                                            
            for i = #self.projectiles, 1, -1 do                             --* check collision between entity and projectiles 
                local projectile = self.projectiles[i]

                if entity:collides(projectile:getHitbox()) then             --* if entity collides with projectile then
                    gSounds['hit-enemy']:play()                             --* play a hit-enemy sound 
                    entity:damage(1)                                        --* entity is removed from game

                    projectile.collided = true                              --* enable the projectile.collided flag
                end
            end
        end
    end

    for i = #self.objects, 1, -1 do                                         --* update de amount of objects
        local object = self.objects[i]                      
        object:update(dt)

        -- trigger collision callback on object
        if self.player:collides(object) then                
            object:onCollide()

            if object.consumable then                                       --* If collided object is consumable then
                table.remove(self.objects, i)                               --* remove the object from the game
            end
        end
    end
end

function Room:render()
    for y = 1, self.height do
        for x = 1, self.width do
            local tile = self.tiles[y][x]
            love.graphics.draw(gTextures['tiles'], gFrames['tiles'][tile.id],
                (x - 1) * TILE_SIZE + self.renderOffsetX + self.adjacentOffsetX, 
                (y - 1) * TILE_SIZE + self.renderOffsetY + self.adjacentOffsetY)
        end
    end

    -- render doorways; stencils are placed where the arches are after so the player can
    -- move through them convincingly
    for k, doorway in pairs(self.doorways) do
        doorway:render(self.adjacentOffsetX, self.adjacentOffsetY)
    end

    for k, object in pairs(self.objects) do
        object:render(self.adjacentOffsetX, self.adjacentOffsetY)
    end

    for k, projectile in pairs(self.projectiles) do                         --* render projectiles
        projectile:render(self.adjacentOffsetX, self.adjacentOffsetY)
    end

    for k, entity in pairs(self.entities) do
        if not entity.dead then entity:render(self.adjacentOffsetX, self.adjacentOffsetY) end
    end

    -- stencil out the door arches so it looks like the player is going through
    love.graphics.stencil(function()
        -- left
        love.graphics.rectangle('fill', -TILE_SIZE - 6, MAP_RENDER_OFFSET_Y + (MAP_HEIGHT / 2) * TILE_SIZE - TILE_SIZE,
            TILE_SIZE * 2 + 6, TILE_SIZE * 2)
        
        -- right
        love.graphics.rectangle('fill', MAP_RENDER_OFFSET_X + (MAP_WIDTH * TILE_SIZE) - 6,
            MAP_RENDER_OFFSET_Y + (MAP_HEIGHT / 2) * TILE_SIZE - TILE_SIZE, TILE_SIZE * 2 + 6, TILE_SIZE * 2)
        
        -- top
        love.graphics.rectangle('fill', MAP_RENDER_OFFSET_X + (MAP_WIDTH / 2) * TILE_SIZE - TILE_SIZE,
            -TILE_SIZE - 6, TILE_SIZE * 2, TILE_SIZE * 2 + 12)
        
        --bottom
        love.graphics.rectangle('fill', MAP_RENDER_OFFSET_X + (MAP_WIDTH / 2) * TILE_SIZE - TILE_SIZE,
            VIRTUAL_HEIGHT - TILE_SIZE - 6, TILE_SIZE * 2, TILE_SIZE * 2 + 12)
    end, 'replace', 1)

    love.graphics.setStencilTest('less', 1)
    
    if self.player then
        self.player:render()
    end

    love.graphics.setStencilTest()
end