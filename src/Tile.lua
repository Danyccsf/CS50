--[[
    GD50
    Match-3 Remake

    -- Tile Class --

    Author: Colton Ogden
    cogden@cs50.harvard.edu

    The individual tiles that make up our game board. Each Tile can have a
    color and a variety, with the varietes adding extra points to the matches.
]]

Tile = Class{}

function Tile:init(x, y, color, variety)   
    
    -- board positions
    self.gridX = x
    self.gridY = y

    -- coordinate positions
    self.x = (self.gridX - 1) * 32
    self.y = (self.gridY - 1) * 32

    -- tile appearance/points
    self.color = color
    self.variety = variety

    self.shiny = math.random() > 0.85            -- * Add a shiny random variable with a probability of 15%
   
end

function Tile:render(x, y)
    
    -- draw shadow
    love.graphics.setColor(0.13, 0.13, 0.2, 1)
    love.graphics.draw(gTextures['main'], gFrames['tiles'][self.color][self.variety],
        self.x + x + 2, self.y + y + 2)

    -- draw tile itself
    love.graphics.setColor(1, 1, 1, 1)
    love.graphics.draw(gTextures['main'], gFrames['tiles'][self.color][self.variety],
        self.x + x, self.y + y)

    if self.shiny then                                -- * This loop draw a rectangle for the shiny tile
        love.graphics.setLineWidth(2)
        love.graphics.setColor(1, 1, 0.5, 1)          -- * The color line to draw the rectangle is Yellow
        love.graphics.rectangle('line', self.x + x, self.y + y, 32, 32, 4)
    end
end