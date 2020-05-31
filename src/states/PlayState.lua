    --[[
    GD50
    Breakout Remake

    -- PlayState Class --

    Author: Colton Ogden
    cogden@cs50.harvard.edu

    Represents the state of the game in which we are actively playing;
    player should control the paddle, with the ball actively bouncing between
    the bricks, walls, and the paddle. If the ball goes below the paddle, then
    the player should lose one point of health and be taken either to the Game
    Over screen if at 0 health or the Serve screen otherwise.
]]

PlayState = Class{__includes = BaseState}

--[[
    We initialize what's in our PlayState via a state table that we pass between
    states as we go from playing to serving.
]]
function PlayState:enter(params)
    self.paddle = params.paddle
    self.bricks = params.bricks
    self.health = params.health
    self.score = params.score
    self.highScores = params.highScores  
    self.level = params.level

    self.recoverPoints = 5000

    self.powerup = Powerup()        -- Initialize the powerups
    self.hasKey = false             -- This flag is true if a key powerup is taken by the paddle, otherwise is false
    self.balls = {params.ball}      -- We replace the variable self.ball for a balls table
    self.ballsCount = 1             -- This flag is to count the number of balls that are in play
    
    -- give ball random starting velocity
    self.balls[1].dx = math.random(-100, 100)     
    self.balls[1].dy = math.random(-50, -60)     
end

function PlayState:update(dt)
    if self.paused then
        if love.keyboard.wasPressed('space') then
            self.paused = false
            gSounds['pause']:play()
        else
            return
        end
    elseif love.keyboard.wasPressed('space') then
        self.paused = true
        gSounds['pause']:play()
        return
    end

    -- update positions based on velocity
    self.paddle:update(dt)
    self.powerup:update(dt)                 -- Update the powerup based on dt
    for k, ball in pairs(self.balls) do     -- Update the balls based on dt
        ball:update(dt)
    end

    if self.powerup.inPlay and self.powerup:collides(self.paddle) then  -- If the powerup is in play and collides with the paddle
        if self.hasKey then                                             -- and also if haskey is enabled then 
            self.powerup.locked = false                                 -- the powerup is unlocked
        end
        
        self.powerup:hit()                                              -- When the powerup is hit by the paddle,
        self.score = self.score + self.powerup.skin * 5                 -- the score is incremented in 5 times of the powerup's skin

        if self.powerup.skin == 10 then                                 -- 10 is the chosen skin for the key powerup, if it skin happens
            self.hasKey = true                                          -- then the haskey flag is enabled
        else                                                            -- otherwise we start an iteration on the balls table
            for i = 1, 2 do                                             -- to generate two more balls that behave as the original
                local ball = Ball(math.random(7))                       
                ball.x = self.balls[1].x
                ball.y = self.balls[1].y
                ball.dx = self.balls[1].dx + math.random(-16, 16)
                ball.dy = self.balls[1].dy + math.random(-16, 16)
                table.insert(self.balls, ball)
                self.ballsCount = self.ballsCount + 1                   
            end
        end
    end

    for key, ball in pairs(self.balls) do           -- Balls movement after collision of with paddle is now implemented for ball table
        if ball:collides(self.paddle) then
            -- raise ball above paddle in case it goes below it, then reverse dy
            ball.y = self.paddle.y - 8
            ball.dy = -ball.dy

           
            -- tweak angle of bounce based on where it hits the paddle
            
            
             -- if we hit the paddle on its left side while moving left...
            if ball.x < self.paddle.x + (self.paddle.width / 2) and self.paddle.dx < 0 then
                ball.dx = -50 + -(8 * (self.paddle.x + self.paddle.width / 2 - ball.x))
        
            -- else if we hit the paddle on its right side while moving right...
            elseif ball.x > self.paddle.x + (self.paddle.width / 2) and self.paddle.dx > 0 then
                ball.dx = 50 + (8 * math.abs(self.paddle.x + self.paddle.width / 2 - ball.x))
            end

            gSounds['paddle-hit']:play()
        end

        -- detect collision across all bricks with the ball
        for k, brick in pairs(self.bricks) do                   

            -- only check collision if we're in play            
            if brick.inPlay and ball:collides(brick) then        -- Balls collision with bricks is now implemented for ball table

                if brick.locked and self.hasKey then
                    brick.locked = false
                    self.hasKey = false
                    self.score = self.score + 2500
                elseif not brick.locked then
                    -- add to score
                    self.score = self.score + (brick.tier * 200 + brick.color * 25) -- add to score
                end

                -- trigger the brick's hit function, which removes it from play
                brick:hit()

                -- if we have enough points, recover a point of health
                if self.score > self.recoverPoints then
                    -- can't go above 3 health
                    self.health = math.min(3, self.health + 1)
                    self.paddle:grow()

                    -- multiply recover points by 2
                    self.recoverPoints = math.min(100000, self.recoverPoints * 2)
                 
                    -- play recover sound effect
                    gSounds['recover']:play()
                end

                -- go to our victory screen if there are no more bricks left
                if self:checkVictory() then
                    gSounds['victory']:play()

                    gStateMachine:change('victory', {
                        level = self.level,
                        paddle = self.paddle,
                        health = self.health,
                        score = self.score,
                        highScores = self.highScores,
                        ball = ball,                            -- self.ball is replace for ball table
                        recoverPoints = self.recoverPoints
                    })
                elseif not self.powerup.inPlay then                             -- If powerup it is not in play
                    self.powerup:spawn(brick.x + brick.width / 2, brick.y)      -- A powerup is spawning from the brick's position
                end

                --
                -- collision code for bricks
                --
                -- we check to see if the opposite side of our velocity is outside of the brick;
                -- if it is, we trigger a collision on that side. else we're within the X + width of
                -- the brick and should check to see if the top or bottom edge is outside of the brick,
                -- colliding on the top or bottom accordingly 
                --
            
                -- left edge; only check if we're moving right, and offset the check by a couple of pixels
                -- so that flush corner hits register as Y flips, not X flips
                if ball.x + 2 < brick.x and ball.dx > 0 then         -- Balls movement after collision with bricks implemented for balls table
                
                    -- flip x velocity and reset position outside of brick
                    ball.dx = -ball.dx
                    ball.x = brick.x - 8
            
                -- right edge; only check if we're moving left, , and offset the check by a couple of pixels
                -- so that flush corner hits register as Y flips, not X flips
                elseif ball.x + 6 > brick.x + brick.width and ball.dx < 0 then

                    -- flip x velocity and reset position outside of brick
                    ball.dx = -ball.dx
                    ball.x = brick.x + 32
            
                -- top edge if no X collisions, always check
                elseif ball.y < brick.y then
                
                    -- flip y velocity and reset position outside of brick
                    ball.dy = -ball.dy
                    ball.y = brick.y - 8
            
                -- bottom edge if no X collisions or top collision, last possibility
                else
                
                    -- flip y velocity and reset position outside of brick
                    ball.dy = -ball.dy
                    ball.y = brick.y + 16
                end

                -- slightly scale the y velocity to speed up the game, capping at +- 150
                if math.abs(ball.dy) < 150 then
                    ball.dy = ball.dy * 1.02
                end

                -- only allow colliding with one brick, for corners
                break
            end
        end

        -- if ball goes below bounds, revert to serve state and decrease health
        if ball.y >= VIRTUAL_HEIGHT then                    -- take into account the balls table 
            if self.ballsCount > 1 then                     -- if the number of balls is greater than one
                table.remove(self.balls, key)               -- remove balls and key
                self.ballsCount = self.ballsCount - 1       -- decrease the number of balls by one
            else
                self.hasKey = false                         -- if there is no key
                self.health = self.health - 1               -- the health is reduced by one
                self.paddle:shrink()                        -- the paddle shrinks
                gSounds['hurt']:play()                      -- a sound effect is play

                if self.health == 0 then
                    gStateMachine:change('game-over', {     
                        score = self.score,
                        highScores = self.highScores
                })
                else
                    gStateMachine:change('serve', {
                        paddle = self.paddle,
                        bricks = self.bricks,
                        health = self.health,
                        score = self.score,
                        highScores = self.highScores,
                        level = self.level,
                        recoverPoints = self.recoverPoints
                    })
                end
            end
        end
    end

    -- for rendering particle systems
    for k, brick in pairs(self.bricks) do
        brick:update(dt)
    end

    if love.keyboard.wasPressed('escape') then
        love.event.quit()
    end
end

function PlayState:render()
    -- render bricks
    for k, brick in pairs(self.bricks) do
        brick:render()
    end

    -- render all particle systems
    for k, brick in pairs(self.bricks) do
        brick:renderParticles()
    end

    self.paddle:render()                    -- render the paddle taking into account its shrink and grow 
    self.powerup:render()                   -- render powerup
    for k, ball in pairs(self.balls) do     -- render the balls table
        ball:render()
    end
    
    renderScore(self.score)
    renderHealth(self.health)
    
    -- pause text, if paused
    if self.paused then
        love.graphics.setFont(gFonts['large'])
        love.graphics.printf("PAUSED", 0, VIRTUAL_HEIGHT / 2 - 16, VIRTUAL_WIDTH, 'center')
    end
end

function PlayState:checkVictory()
    for k, brick in pairs(self.bricks) do
        if brick.inPlay then
            return false
        end 
    end

    return true
end