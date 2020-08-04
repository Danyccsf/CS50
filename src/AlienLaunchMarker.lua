--[[
    GD50
    Angry Birds

    Author: Colton Ogden
    cogden@cs50.harvard.edu
]]

AlienLaunchMarker = Class{}

function AlienLaunchMarker:init(world)
    self.world = world

    -- starting coordinates for launcher used to calculate launch vector
    self.baseX = 90
    self.baseY = VIRTUAL_HEIGHT - 100

    -- shifted coordinates when clicking and dragging launch alien
    self.shiftedX = self.baseX
    self.shiftedY = self.baseY

    -- rotation for the trajectory arrow
    self.rotation = 0

    -- whether our arrow is showing where we're aiming
    self.aiming = false

    -- whether we launched the alien and should stop rendering the preview
    self.launched = false

    -- our alien we will eventually spawn
    self.aliens = {}                                                            --* Add a table for aliens

    self.playerCollided = false                                                 --* this flag gets triggered when player collides with something 
end

function AlienLaunchMarker:update(dt)
    
    -- perform everything here as long as we haven't launched yet
    if not self.launched then

        -- grab mouse coordinates
        local x, y = push:toGame(love.mouse.getPosition())
        
        -- if we click the mouse and haven't launched, show arrow preview
        if love.mouse.wasPressed(1) and not self.launched then
            self.aiming = true

        -- if we release the mouse, launch an Alien
        elseif love.mouse.wasReleased(1) and self.aiming then
            self.launched = true
                                                                                --* Add the players in the player's table
            -- spawn new alien in the world, passing in user data of player
            table.insert(self.aliens, Alien(self.world, 'round', self.shiftedX, self.shiftedY, 'Player'))    

            -- apply the difference between current X,Y and base X,Y as launch vector impulse
            self.aliens[1].body:setLinearVelocity((self.baseX - self.shiftedX) * 10, (self.baseY - self.shiftedY) * 10)

            -- make the alien pretty bouncy
            self.aliens[1].fixture:setRestitution(0.4)                          --* set the Restitution for first player
            self.aliens[1].body:setAngularDamping(1)                            --* set the Angular Damping for first player

            -- we're no longer aiming
            self.aiming = false

        -- re-render trajectory
        elseif self.aiming then
            self.rotation = self.baseY - self.shiftedY * 0.9
            self.shiftedX = math.min(self.baseX + 30, math.max(x, self.baseX - 30))
            self.shiftedY = math.min(self.baseY + 30, math.max(y, self.baseY - 30))
        end
    elseif self.launched then                                                   --* If the player is launcehd    
        if love.keyboard.isDown('space') and not self.playerCollided then       --* if space is pressed and the player hasn't collided

            self.playerCollided = true                                          --* this flag indicates that player has collided

            for i = 2, 3 do
                local posX, posY = self.aliens[1].body:getPosition()            --* get the initial position for each spawned player
                local velX, velY = self.aliens[1].body:getLinearVelocity()      --* get the initial velocity for each spawned player

                table.insert(self.aliens, Alien(self.world, 'round', posX, posY, 'Player'))
                
                if i == 2 then                                                  --* set the velocity of each player
                    velX = velX + 40                                            --* above the first player
                    velY = velY - 40
                else
                    velX = velX + 40                                            --* below the first player
                    velY = velY + 40
                end

                self.aliens[i].body:setLinearVelocity(velX, velY)               --* velocities and properties similar to the first player
                self.aliens[i].fixture:setRestitution(0.4)
                self.aliens[i].body:setAngularDamping(1)
            end
        end
    end
end

function AlienLaunchMarker:render()
    if not self.launched then
        
        -- render base alien, non physics based
        love.graphics.draw(gTextures['aliens'], gFrames['aliens'][9], 
            self.shiftedX - 17.5, self.shiftedY - 17.5)

        if self.aiming then
            
            -- render arrow if we're aiming, with transparency based on slingshot distance
            local impulseX = (self.baseX - self.shiftedX) * 10
            local impulseY = (self.baseY - self.shiftedY) * 10

            -- draw 6 circles simulating trajectory of estimated impulse
            local trajX, trajY = self.shiftedX, self.shiftedY
            local gravX, gravY = self.world:getGravity()

            -- http://www.iforce2d.net/b2dtut/projected-trajectory
            for i = 1, 90 do
                
                -- magenta color that starts off slightly transparent
                love.graphics.setColor(1, 0.31, 1, (1 / 12) * i)
                
                -- trajectory X and Y for this iteration of the simulation
                trajX = self.shiftedX + i * 1/60 * impulseX
                trajY = self.shiftedY + i * 1/60 * impulseY + 0.5 * (i * i + i) * gravY * 1/60 * 1/60

                -- render every fifth calculation as a circle
                if i % 5 == 0 then
                    love.graphics.circle('fill', trajX, trajY, 3)
                end
            end
        end
        
        love.graphics.setColor(1, 1, 1, 1)
    else 
    	for k, alien in pairs(self.aliens) do                                   --* Iterate over all the players to render
        	alien:render()
    	end
    end
end