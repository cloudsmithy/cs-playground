package methods

import (
	"image"
	"image/color"
)

// 练习：图像（Tour 第 25 页）
//
// 题目和提示见 README.md 的「25. 练习：图像」。

// Image 是一张自己定义的图片，实现 image.Image 接口要的三个方法。
// 需要什么字段（比如宽、高）自己加。
type Image struct{}

// ColorModel 返回图片的颜色模型。
func (m Image) ColorModel() color.Model {
	panic("TODO: 自己实现")
}

// Bounds 返回图片的范围，也就是左上角和右下角。
func (m Image) Bounds() image.Rectangle {
	panic("TODO: 自己实现")
}

// At 返回坐标 (x, y) 处像素的颜色。
func (m Image) At(x, y int) color.Color {
	panic("TODO: 自己实现")
}
