--[[
    GD50
    Legend of Zelda

    Author: Colton Ogden
    cogden@cs50.harvard.edu
]]

PlayerLiftPot = Class{__includes = BaseState}

function PlayerLiftPot:init(player)                                                     --* pass player as a params 
    self.player = player
end

function PlayerLiftPot:enter(params)
    self.pot = params.pot                                                               --* add the pots
    self.player:changeAnimation('pot-lift-' .. self.player.direction)                   --* change the animation to pot-lift

    self.lastFrame = 1                                                                  
    self.potFirst = true                                                                --* this flag is for the first pot to lift
    
    local direction = self.player.direction                                             --* Pot tracking position of a player
    if direction == 'left' then
        self.player.x = self.pot.x + self.pot.width - self.player.width / 2
        self.player.y = self.pot.y + self.pot.height - self.player.height
    elseif direction == 'right' then
        self.player.x = self.pot.x - self.player.width / 2
        self.player.y = self.pot.y + self.pot.height - self.player.height
    elseif direction == 'up' then
        self.player.x = self.pot.x
        self.player.y = self.pot.y
    else
        self.player.x = self.pot.x
        self.player.y = self.pot.y - self.player.height / 2
        self.potFirst = false
    end
end

function PlayerLiftPot:update(dt)
    local currentFrame = self.player.currentAnimation.currentFrame

    if self.player.currentAnimation.timesPlayed > 0 then                            --* if we've played at least once then reset timesPlayed
        self.player.currentAnimation.timesPlayed = 0                                 

        self.pot.v = 14                                                             --* update the vertical speed an x and y pot positions
        self.pot.x = self.player.x                                                  
        self.pot.y = self.player.y + self.player.height - self.pot.height           

        self.player:changeState('idle', { pot = self.pot })                         --* change to idle state passing the pot object
    elseif currentFrame ~= self.lastFrame then                                      
        if currentFrame == 2 then                                                   
            self.pot.v = 8                                                          --* update speed of pot for the last frame
            self.lastFrame = currentFrame                                           
        end
    end
end

function PlayerLiftPot:render()                                                     --* render the lifted pot 

    if self.potFirst then
        self.pot:render(0, 0)
    end

    local anim = self.player.currentAnimation
    love.graphics.draw(gTextures[anim.texture], gFrames[anim.texture][anim:getCurrentFrame()],
        math.floor(self.player.x - self.player.offsetX), math.floor(self.player.y - self.player.offsetY))

    if not self.potFirst then
        self.pot:render(0, 0)
    end
end