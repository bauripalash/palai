package main

import (
	"flopland/flop"
	"log"

	"github.com/hajimehoshi/ebiten/v2"
)

func main() {
	ebiten.SetWindowSize(flop.DEF_FLOPS_SCRN_WIDTH, flop.DEF_FLOPS_SCRN_HEIGHT)
	ebiten.SetWindowTitle("flopland")
	if err := ebiten.RunGame(flop.NewGame()); err != nil {
		log.Fatal(err)
	}
}
