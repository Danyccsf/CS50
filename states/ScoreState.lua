--[[
    ScoreState Class
    Author: Colton Ogden
    cogden@cs50.harvard.edu

    A simple state used to display the player's score before they
    transition back into the play state. Transitioned to from the
    PlayState when they collide with a Pipe.
]]

ScoreState = Class{__includes = BaseState}

-- Get the images for rewarding a player according to its scoring.
local bronze = love.graphics.newImage('bronzebird.png')
local silver = love.graphics.newImage('silverbird.png')
local gold = love.graphics.newImage('goldbird.png')

-- Get the width for image of a medal (any of them because their dimensions are the same)
MEDALWIDTH = bronze:getWidth()

--[[
    When we enter the score state, we expect to receive the score
    from the play state so we know what to render to the State.
]]
function ScoreState:enter(params)
    self.score = params.score
end

function ScoreState:update(dt)
    -- go back to play if enter is pressed
    if love.keyboard.wasPressed('enter') or love.keyboard.wasPressed('return') then
        gStateMachine:change('countdown')
    end

end

function ScoreState:render()

    -- simply render the score to the middle of the screen
    love.graphics.setFont(flappyFont)
    love.graphics.printf('Oof! You lost!', 0, 24, VIRTUAL_WIDTH, 'center')

    love.graphics.setFont(mediumFont)
    love.graphics.printf('Score: ' .. tostring(self.score), 0, 55, VIRTUAL_WIDTH, 'center')

    love.graphics.printf('Press Enter to Play Again!', 0, 250, VIRTUAL_WIDTH, 'center')

    -- A player get the medal of bronze if its scoring is from 5 to 9:
    if self.score >= 5 and self.score < 10 then
        love.graphics.draw(bronze, VIRTUAL_WIDTH /2 - MEDALWIDTH / 2, 100)
        love.graphics.setFont(mediumFont)
        love.graphics.printf('Congratulations, you got a Bronze Medal!', 0, 70, VIRTUAL_WIDTH, 'center')
    end
    
    -- A player get the medal of silver if its scoring is from 10 to 19:
    if self.score >= 10 and self.score < 20 then
        love.graphics.draw(silver, VIRTUAL_WIDTH /2 - MEDALWIDTH / 2, 100)
        love.graphics.setFont(mediumFont)
        love.graphics.printf('Congratulations, you got a Silver Medal!', 0, 70, VIRTUAL_WIDTH, 'center')
    end

    -- A player get the medal of silver if its scoring is 20 o more:
    if self.score >= 20  then
        love.graphics.draw(gold, VIRTUAL_WIDTH / 2 - MEDALWIDTH / 2, 100)
        love.graphics.setFont(mediumFont)
        love.graphics.printf('Congratulations, you got a Gold Medal!', 0, 70, VIRTUAL_WIDTH, 'center')
    end
end