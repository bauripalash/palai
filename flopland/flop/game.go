package flop

import (
	"github.com/hajimehoshi/ebiten/v2"
)

type FlopGame struct {
	ch FlopChar
	ctr uintptr
}

func NewGame() *FlopGame {
	return &FlopGame{
		ch: FlopChar{100, 100},
		ctr: 0,
	}
}

func (g *FlopGame) Update() error {
	if g.ctr % 2 == 0{
		g.ch.posX += 1;
	}

	if g.ctr % 3 == 0{
		g.ch.posY += 1;
	}

	g.ctr++;
	return nil
}

func (g *FlopGame) Draw(screen *ebiten.Image) {
	screen.Fill(AquaverseNamed[0].Color)
	g.ch.Draw(screen)
}

func (g *FlopGame) Layout(outWidth, outHeight int) (int, int) {
	return DEF_FLOPS_SCRN_WIDTH, DEF_FLOPS_SCRN_HEIGHT
}
