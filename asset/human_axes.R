# Place the overhead body render (asset/human_top.png, made by asset/human_top.py) on axes
# in centizem, after Figure 3 of Krabben et al. (2011). Run from the project root:
#   Rscript asset/human_axes.R
# Writes asset/human_axes.png (light mode) and asset/human_axes_dark.png (dark mode).
img <- png::readPNG("asset/human_top.png")

# Values printed by asset/human_top.py (Blender metres)
extent   <- c(-0.8, 0.8, -0.33744, 1.26256)  # image left, right, bottom, top
shoulder <- c(0.2132, 0.2119)                # upperarm01.R head, becomes the origin
tip      <- c(0.1743, 0.8726)                # finger3-3.R tail (middle fingertip)

cz_per_m <- 250                                  # 80 cm = 200 cz
k <- 0.80 / sqrt(sum((tip - shoulder)^2))        # scale the body so the arm reaches 80 cm
shift_cz <- 6                                    # move the body forward (up)
to_x <- function(bx) -(bx - shoulder[1]) * k * cz_per_m  # x axis runs right to left
to_z <- function(by)  (by - shoulder[2]) * k * cz_per_m + shift_cz

draw <- function(file, fg) {
  # 595 x 804 px plot region = 185 x 250 cz, so the 1:1 aspect ratio keeps xlim exact
  png(file, 691, 900, res = 150, bg = "transparent")
  par(mar = c(2.6, 2.6, 0.6, 0.6), mgp = c(1.4, 0.4, 0), tcl = -0.3,
      fg = fg, col.axis = fg, col.lab = fg)
  plot(NA, xlim = c(164, -21), ylim = c(-25, 225), asp = 1, xaxs = "i", yaxs = "i",
       xlab = "centizem", ylab = "centizem")
  rasterImage(img, to_x(extent[1]), to_z(extent[3]), to_x(extent[2]), to_z(extent[4]))
  box()
  invisible(dev.off())
}
draw("asset/human_axes.png", "black")
draw("asset/human_axes_dark.png", "white")
