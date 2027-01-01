package flop

import (
	"github.com/hajimehoshi/ebiten/v2"
	"github.com/hajimehoshi/ebiten/v2/vector"
)

const (
	FlopCharSize = 50
)

type FlopChar struct {
	posX float32
	posY float32
}

func (c *FlopChar) Draw(scrn *ebiten.Image) {
	vector.StrokeCircle(
		scrn,
		c.posX-FlopCharSize/2,
		c.posY-FlopCharSize,
		20,
		10,
		AquaverseNamed[6].Color,
		false,
	)
	vector.FillCircle(
		scrn,
		c.posX-FlopCharSize/2,
		c.posY-FlopCharSize,
		20,
		DontFrogetNamed[4].Color,
		false,
	)
	vector.StrokeCircle(
		scrn,
		c.posX+FlopCharSize/2,
		c.posY-FlopCharSize,
		20,
		10,
		AquaverseNamed[6].Color,
		false,
	)
	vector.FillCircle(
		scrn,
		c.posX+FlopCharSize/2,
		c.posY-FlopCharSize,
		20,
		DontFrogetNamed[4].Color,
		false,
	)
	vector.FillCircle(
		scrn,
		c.posX,
		c.posY,
		FlopCharSize,
		AquaverseNamed[5].Color,
		false,
	)
}
