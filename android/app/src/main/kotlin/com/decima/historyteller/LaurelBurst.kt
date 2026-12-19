package com.decima.historyteller

import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.drawscope.withTransform
import androidx.compose.ui.unit.dp
import kotlin.math.abs
import kotlin.math.cos
import kotlin.math.sin
import kotlin.random.Random

private data class Petal(
    val side: Int, val kind: Int, val delay: Float, val reach: Float, val rise: Float,
    val spin: Float, val phase: Float, val radius: Float, val color: Color
)

// Two short sprays from the book corners. No text glyphs or per-particle composables.
@Composable
internal fun LaurelBurst() {
    val particles = remember {
        val foil = listOf(Color(0xFFB32C38), Color(0xFFFFCB44), Color(0xFF268778), Color(0xFFED7342))
        List(104) { i ->
            val kind = (i / 2) % 5
            Petal(if (i % 2 == 0) 1 else -1, kind, Random.nextFloat() * .24f,
                .07f + Random.nextFloat() * .49f, .52f + Random.nextFloat() * .66f,
                Random.nextFloat() * 480f + 150f, Random.nextFloat() * 6.28f,
                4f + Random.nextFloat() * 5f, foil.random())
        }
    }
    val leaf = remember { Path().apply {
        moveTo(-1f, 0f)
        cubicTo(-.45f, -.61f, .45f, -.61f, 1f, 0f)
        cubicTo(.45f, .61f, -.45f, .61f, -1f, 0f)
        close()
    } }
    val sparkle = remember { Path().apply {
        moveTo(0f,-1f)
        lineTo(.19f,-.2f); lineTo(.8f,0f); lineTo(.19f,.2f)
        lineTo(0f,1f); lineTo(-.19f,.2f); lineTo(-.8f,0f); lineTo(-.19f,-.2f)
        close()
    } }
    val clock = remember { Animatable(0f) }
    LaunchedEffect(Unit) { clock.animateTo(2.4f, tween(2400, easing = LinearEasing)) }
    Canvas(Modifier.fillMaxSize()) {
        val now = clock.value
        for (p in particles) {
            val t = (now - p.delay) / 1.65f
            if (t !in 0f..1.25f) continue
            val x = size.width * (.025f + p.reach * (1f - (1f-t)*(1f-t))) +
                10.dp.toPx() * sin(p.phase + t*10f)
            val y = size.height * (.93f - 4f * p.rise * t * (1f-t))
            val alpha = ((1.04f-t)*4f).coerceIn(0f,1f)
            if (alpha == 0f || y < -16.dp.toPx()) continue
            val r = p.radius.dp.toPx()
            val turn = abs(cos(p.phase + 12f*t))
            withTransform({
                translate(if (p.side == 1) x else size.width - x, y)
                rotate(p.side * (p.phase*57f + t*p.spin), Offset.Zero)
                scale(r, r * (if (p.kind == 0) 1f else .18f + .82f*turn), Offset.Zero)
            }) {
                when (p.kind) {
                    0 -> {
                        drawPath(sparkle, Color(0xFFE69613), alpha)
                        drawPath(sparkle, Color(0xFFFFF8BA), alpha * turn)
                    }
                    1, 2 -> {
                        drawPath(leaf, if (p.kind == 1) Color(0xFFE4A12D) else Color(0xFF74933F), alpha)
                        drawLine(Color(0xFFFFEBA0), Offset(-.95f,0f), Offset(.8f,0f), .12f, alpha=alpha)
                    }
                    else -> drawRect(p.color, Offset(-.72f,-.34f), Size(1.44f,.68f),alpha)
                }
            }
        }
    }
}
