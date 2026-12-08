# Place the overhead body render (suppl/human_top.png, made by suppl/human_top.py) on axes
# in centizem, after Figure 3 of Krabben et al. (2011). Run from the project root:
#   Rscript suppl/human_axes.R
# Writes asset/human_axes.png (light mode) and asset/human_axes_dark.png (dark mode).
img <- png::readPNG("suppl/human_top.png")

# Positions written by suppl/human_top.py (Blender metres)
pts <- read.csv("suppl/human_top.csv", row.names = 1)
extent   <- c(pts["lower_left", "x"], pts["upper_right", "x"],
              pts["lower_left", "y"], pts["upper_right", "y"])  # image left, right, bottom, top
shoulder <- unlist(pts["shoulder", ])  # shoulder joint, becomes the origin
tip      <- unlist(pts["tip", ])       # middle fingertip

cz_per_m <- 250                                  # 80 cm = 200 cz
k <- 0.80 / sqrt(sum((tip - shoulder)^2))        # scale the body so the arm reaches 80 cm
shift_cz <- 6                                    # move the body forward (up)
to_x <- function(bx) -(bx - shoulder[1]) * k * cz_per_m  # x axis runs right to left
to_z <- function(by)  (by - shoulder[2]) * k * cz_per_m + shift_cz

draw <- function(file, fg) {
  # 553 x 804 px plot region = 172 x 250 cz, so the 1:1 aspect ratio keeps xlim exact
  png(file, 649, 900, res = 150, bg = "transparent")
  par(mar = c(2.6, 2.6, 0.6, 0.6), mgp = c(1.4, 0.4, 0), tcl = -0.3,
      fg = fg, col.axis = fg, col.lab = fg)
  plot(NA, xlim = c(151, -21), ylim = c(-25, 225), asp = 1, xaxs = "i", yaxs = "i",
       xlab = "centizem", ylab = "centizem")
  rasterImage(img, to_x(extent[1]), to_z(extent[3]), to_x(extent[2]), to_z(extent[4]))
  box()
  invisible(dev.off())
}
draw("asset/human_axes.png", "black")
draw("asset/human_axes_dark.png", "white")
