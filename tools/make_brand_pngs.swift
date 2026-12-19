// Renders TallyBin's PNG brand files with CoreGraphics (no extra tools needed on macOS).
// Run from the repo root:  swift tools/make_brand_pngs.swift path/to/InterVariable.ttf
import Foundation
import CoreGraphics
import CoreText
import ImageIO
import UniformTypeIdentifiers

func hex(_ s: String, _ a: CGFloat = 1) -> CGColor {
    let v = Int(s.dropFirst(), radix: 16)!
    return CGColor(srgbRed: CGFloat((v >> 16) & 255) / 255, green: CGFloat((v >> 8) & 255) / 255, blue: CGFloat(v & 255) / 255, alpha: a)
}
let green = hex("#1F6F5C"), launch = hex("#14453A"), white = hex("#FFFFFF"), amber = hex("#F5A524"), ink = hex("#14201C"), mint = hex("#CDEBE0")

func context(_ w: Int, _ h: Int) -> CGContext {
    let c = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0,
                      space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
    c.translateBy(x: 0, y: CGFloat(h)); c.scaleBy(x: 1, y: -1)  // top-left origin, like SVG
    return c
}
func save(_ c: CGContext, _ path: String) {
    let img = c.makeImage()!
    let dest = CGImageDestinationCreateWithURL(URL(fileURLWithPath: path) as CFURL, UTType.png.identifier as CFString, 1, nil)!
    CGImageDestinationAddImage(dest, img, nil); CGImageDestinationFinalize(dest)
    print(path)
}
// The mark on its 100-unit grid (same geometry as tools/make_brand_svgs.py).
func drawGlyph(_ c: CGContext, x: CGFloat, y: CGFloat, size: CGFloat, color: CGColor) {
    let s = size / 100
    c.saveGState(); c.translateBy(x: x, y: y); c.scaleBy(x: s, y: s)
    c.setFillColor(color); c.setStrokeColor(color); c.setLineWidth(4.6); c.setLineCap(.round)
    c.addPath(CGPath(roundedRect: CGRect(x: 10, y: 20, width: 80, height: 10), cornerWidth: 4, cornerHeight: 4, transform: nil)); c.fillPath()
    let bin = CGMutablePath()
    bin.move(to: CGPoint(x: 15, y: 32.5)); bin.addLine(to: CGPoint(x: 85, y: 32.5)); bin.addLine(to: CGPoint(x: 81, y: 74.5))
    bin.addQuadCurve(to: CGPoint(x: 74.5, y: 80.5), control: CGPoint(x: 80.5, y: 80.5)); bin.addLine(to: CGPoint(x: 25.5, y: 80.5))
    bin.addQuadCurve(to: CGPoint(x: 19, y: 74.5), control: CGPoint(x: 19.5, y: 80.5)); bin.closeSubpath()
    bin.addPath(CGPath(roundedRect: CGRect(x: 26, y: 38, width: 48, height: 35), cornerWidth: 5, cornerHeight: 5, transform: nil))
    c.addPath(bin); c.fillPath(using: .evenOdd)
    for vx in [38, 46, 54, 62] as [CGFloat] { c.move(to: CGPoint(x: vx, y: 43.5)); c.addLine(to: CGPoint(x: vx, y: 67.5)) }
    c.move(to: CGPoint(x: 33.5, y: 63.5)); c.addLine(to: CGPoint(x: 66.5, y: 47.5)); c.strokePath()
    c.restoreGState()
}
func drawTile(_ c: CGContext, x: CGFloat, y: CGFloat, size: CGFloat, fill: CGColor, radius: CGFloat? = nil) {
    let r = radius ?? size * 14 / 64
    c.addPath(CGPath(roundedRect: CGRect(x: x, y: y, width: size, height: size), cornerWidth: r, cornerHeight: r, transform: nil))
    c.setFillColor(fill); c.fillPath()
    drawGlyph(c, x: x, y: y, size: size, color: white)
}

let fontURL = URL(fileURLWithPath: CommandLine.arguments[1])
CTFontManagerRegisterFontsForURL(fontURL as CFURL, .process, nil)
let base = (CTFontManagerCreateFontDescriptorsFromURL(fontURL as CFURL) as! [CTFontDescriptor])[0]
func inter(_ size: CGFloat, _ weight: Int) -> CTFont {
    let wghtTag = 0x77676874 // 'wght'
    let d = CTFontDescriptorCreateCopyWithAttributes(base, [kCTFontVariationAttribute: [wghtTag: weight]] as CFDictionary)
    return CTFontCreateWithFontDescriptor(d, size, nil)
}
func text(_ c: CGContext, _ s: String, x: CGFloat, baseline: CGFloat, font: CTFont, color: CGColor, tracking: CGFloat = 0) -> CGFloat {
    let attrs: [NSAttributedString.Key: Any] = [.init(kCTFontAttributeName as String): font, .init(kCTForegroundColorAttributeName as String): color, .init(kCTKernAttributeName as String): tracking]
    let line = CTLineCreateWithAttributedString(NSAttributedString(string: s, attributes: attrs))
    c.saveGState(); c.textMatrix = .identity
    c.translateBy(x: x, y: baseline); c.scaleBy(x: 1, y: -1)
    c.textPosition = .zero; CTLineDraw(line, c); c.restoreGState()
    return CGFloat(CTLineGetTypographicBounds(line, nil, nil, nil))
}

let out = "assets/brand/"
// Favicons and icons: full tile, rounded for browser tabs; square for Apple (iOS rounds it).
for (name, size, rounded) in [("favicon-32.png", 32, true), ("favicon-192.png", 192, true), ("favicon-512.png", 512, true), ("apple-touch-icon.png", 180, false)] {
    let c = context(size, size)
    drawTile(c, x: 0, y: 0, size: CGFloat(size), fill: green, radius: rounded ? nil : 0)
    save(c, out + name)
}

// Social preview, 1200 x 630.
let W = 1200, H = 630
let c = context(W, H)
let grad = CGGradient(colorsSpace: CGColorSpace(name: CGColorSpace.sRGB)!, colors: [launch, green] as CFArray, locations: [0, 1])!
c.drawLinearGradient(grad, start: CGPoint(x: 0, y: 0), end: CGPoint(x: 1200, y: 630), options: [])
// Faint bin pattern on the right.
for row in 0..<4 { for col in 0..<4 {
    drawGlyph(c, x: 840 + CGFloat(col) * 120 - CGFloat(row % 2) * 60, y: 43 + CGFloat(row) * 150, size: 104, color: hex("#FFFFFF", 0.07))
} }
c.setShadow(offset: CGSize(width: 0, height: 12), blur: 30, color: hex("#000000", 0.35))
c.beginTransparencyLayer(auxiliaryInfo: nil)  // one shadow for the whole tile
drawTile(c, x: 80, y: 92, size: 132, fill: green)
c.endTransparencyLayer()
c.setShadow(offset: .zero, blur: 0, color: nil)
_ = text(c, "TallyBin", x: 240, baseline: 192, font: inter(96, 800), color: white, tracking: -2)
_ = text(c, "Know what’s on the shelf.", x: 80, baseline: 320, font: inter(56, 700), color: white, tracking: -1)
_ = text(c, "Keep it on your device.", x: 80, baseline: 388, font: inter(56, 700), color: mint, tracking: -1)
_ = text(c, "Offline inventory for iPhone and iPad · Scan · Count · Low-stock alerts", x: 80, baseline: 456, font: inter(26, 500), color: mint)
// Amber pill.
let pillFont = inter(26, 700)
let label = "Coming soon to the App Store"
let lw = CGFloat(CTLineGetTypographicBounds(CTLineCreateWithAttributedString(NSAttributedString(string: label, attributes: [.init(kCTFontAttributeName as String): pillFont])), nil, nil, nil))
c.addPath(CGPath(roundedRect: CGRect(x: 80, y: 504, width: lw + 56, height: 56), cornerWidth: 28, cornerHeight: 28, transform: nil))
c.setFillColor(amber); c.fillPath()
_ = text(c, label, x: 108, baseline: 541, font: pillFont, color: ink)
save(c, out + "og-image.png")  // then: sips -s format jpeg -s formatOptions 82 assets/brand/og-image.png --out assets/brand/og-image.jpg
