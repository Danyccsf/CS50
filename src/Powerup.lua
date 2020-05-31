Powerup = Class {} -- Powerup is a class that contain the values and attributes for the powerup.

function Powerup:init()
	self.x = 0
	self.y = 0
	self.width = 16		-- positional and dimensional variables
	self.height = 16
	self.dy = 90 	-- These variables are for tracking of velocity on both the X and Y axis. The powerups will drop slowly
	self.skin = 9
	self.color = 1
	self.inPlay = false	
	self.psystem = love.graphics.newParticleSystem(gTextures['particle'], 16)
	self.psystem:setParticleLifetime(0.5, 1)
	self.psystem:setLinearAcceleration(-15, 0, 15, 80)
	self.psystem:setEmissionArea('normal', 6, 6)
end

function Powerup:spawn(x, y) -- Spawnning the ball in a position.
	-- 10% chance to get a powerup
	if math.random() > 0.9 then
		self.x = x - self.width / 2
		self.y = y
		self.skin = math.random() > 0.5 and 9 or 10
		self.color = self.skin == 10 and 5 or 1
		self.inPlay = true
		gSounds['powerup-spawn']:play()		-- a sound effect plays for spawnning the ball
	end
end

function Powerup:hit()  -- Determine if the powerup collides with the paddle and a sound effect plays.
	self.inPlay = false
	self.psystem:setColors(
		paletteColors[self.color].r,
		paletteColors[self.color].g,
		paletteColors[self.color].b,
		55,
		paletteColors[self.color].r,
		paletteColors[self.color].g,
		paletteColors[self.color].b,
		0
	)
	self.psystem:emit(16)
	gSounds['powerup-pickup']:play()		-- a sound effect plays for pickup the ball
end

function Powerup:collides(target)   -- The Collides function is similar to the ball AABB collides detection
	if self.x > target.x + target.width or target.x > self.x + self.width then
		return false
	end
	
	if self.y > target.y + target.height or target.y > self.y + self.height then
		return false
	end
	
	return true 
end

function Powerup:update(dt) 	-- Check if the powerup hasn't been taken by the player.
	self.psystem:update(dt)

	if self.inPlay then   	-- When the powerup is spawnning from the brick, it will be rendered and coming down
		self.y = self.y + self.dy * dt
		
		if self.y >= VIRTUAL_HEIGHT then 	-- If the powerup leaves the stage, it will set it to false.
			self.inPlay = false
		end
	end
end

function Powerup:render()   	-- Assign a skin from the spreadsheet to the powerups when they are in play.
	if self.inPlay then   
		love.graphics.draw(gTextures['main'], gFrames['powerups'][self.skin], self.x, self.y)
	end
	
	love.graphics.draw(self.psystem, self.x + self.width / 2, self.y + self.height / 2)
end
		