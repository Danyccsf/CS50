--[[
    GD50
    Legend of Zelda

    Author: Colton Ogden
    cogden@cs50.harvard.edu
]]

PlayerThrowPot = Class{__includes = BaseState}

function PlayerThrowPot:init(player, dungeon)                                       --* pass player and dungeon as a params 
    self.player = player                                                                    
    self.dungeon = dungeon                                                                  
end

function PlayerThrowPot:enter(params)
    self.pot = params.pot                                                           --* add the pots
    self.player:changeAnimation('pot-throw-' .. self.player.direction)              --* change the animation to pot-throw

                                                                                    --* this logic turns pot into projectile
    local dx = 0
    local dy = 0
    local direction = self.player.direction
    if direction == 'left' then                                                     --* projectile directions are the opposite of player
        dx = THROWSPEED
    elseif direction == 'right' then
        dx = -THROWSPEED
    elseif direction == 'up' then
        dy = THROWSPEED
    else
        dy = -THROWSPEED
    end

    local projectile = Projectile(self.pot, dx, dy)
    table.insert(self.dungeon.currentRoom.projectiles, projectile)                  --* create pot projectiles
end

function PlayerThrowPot:update(dt)
    if self.player.currentAnimation.timesPlayed > 0 then                            --* if we've played at least once then reset timesPlayed
        self.player.currentAnimation.timesPlayed = 0
        self.player:changeState('idle', { pot = nil })                              --* change to idle state passing the pot object
    end
end

function PlayerThrowPot:render()                                                    --* render the thrown pot
    local anim = self.player.currentAnimation
    love.graphics.draw(gTextures[anim.texture], gFrames[anim.texture][anim:getCurrentFrame()],
        math.floor(self.player.x - self.player.offsetX), math.floor(self.player.y - self.player.offsetY))

    self.pot:render(0, 0)
end