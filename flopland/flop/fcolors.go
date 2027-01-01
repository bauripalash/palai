package flop

import "image/color"

type NamedColor struct {
	Name  string
	Color color.RGBA
}

var AquaverseNamed = []NamedColor{
	{Name: "Abyssal0", Color: color.RGBA{R: 0, G: 9, B: 36, A: 255}},
	{Name: "NavalNight1", Color: color.RGBA{R: 4, G: 27, B: 56, A: 255}},
	{Name: "DeepTrench2", Color: color.RGBA{R: 9, G: 54, B: 89, A: 255}},
	{Name: "SapphireCurrent3", Color: color.RGBA{R: 20, G: 93, B: 135, A: 255}},
	{Name: "PagodaTeal4", Color: color.RGBA{R: 34, G: 131, B: 153, A: 255}},
	{Name: "Lagoon5", Color: color.RGBA{R: 49, G: 176, B: 176, A: 255}},
	{Name: "ReefAqua6", Color: color.RGBA{R: 70, G: 207, B: 179, A: 255}},
	{Name: "Seafoam7", Color: color.RGBA{R: 115, G: 240, B: 198, A: 255}},
	{Name: "Mintastic8", Color: color.RGBA{R: 171, G: 255, B: 209, A: 255}},
	{Name: "MintCream9", Color: color.RGBA{R: 217, G: 255, B: 226, A: 255}},
}

var DontFrogetNamed = []NamedColor{
	{Name: "SlateNavy0", Color: color.RGBA{R: 37, G: 54, B: 87, A: 255}},
	{Name: "PlumDusk1", Color: color.RGBA{R: 111, G: 67, B: 103, A: 255}},
	{Name: "RoseCoral2", Color: color.RGBA{R: 231, G: 109, B: 138, A: 255}},
	{Name: "BlushPetal3", Color: color.RGBA{R: 245, G: 161, B: 161, A: 255}},
	{Name: "LinenRose4", Color: color.RGBA{R: 248, G: 233, B: 229, A: 255}},
	{Name: "GoodraLavender5", Color: color.RGBA{R: 166, G: 154, B: 202, A: 255}},
}
