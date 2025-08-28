import SwiftUI

extension Color {
    static let fiestaPrimary = Color(red: 253/255, green: 216/255, blue: 53/255)
    static let fiestaAccent = Color(red: 229/255, green: 57/255, blue: 53/255)
    static let fiestaSecondary = Color(red: 67/255, green: 160/255, blue: 71/255)
    static let fiestaNeutral = Color.white
    static let fiestaText = Color(red: 33/255, green: 33/255, blue: 33/255)
}

struct FiestaFont {
    static func heading(_ size: CGFloat) -> Font {
        Font.custom("Montserrat-Bold", size: size)
    }
    static func body(_ size: CGFloat) -> Font {
        Font.custom("Montserrat-Regular", size: size)
    }
}