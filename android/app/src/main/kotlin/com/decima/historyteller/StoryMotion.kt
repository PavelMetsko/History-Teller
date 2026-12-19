package com.decima.historyteller

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.Text
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.painter.Painter
import androidx.compose.ui.graphics.drawscope.withTransform
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import org.json.JSONObject

// Timelines use the same feet anchors and 640×360 coordinates as the movie renderer.
internal data class StoryPose(val asset: String, val x: Float, val y: Float, val height: Float,
                              val facing: Float = 1f, val tilt: Float = 0f)
internal data class StoryFrame(val poses: List<StoryPose>, val caption: String?, val flash: Float)
internal class StoryMotion(val frames: List<StoryFrame>) {
    val assets = frames.flatMap { it.poses }.map { it.asset }.distinct()
    val duration get() = frames.size * 40
}

internal fun readMotions(id: String): Map<String, StoryMotion> {
    val source = ContentSync.text("films/$id.json") ?: return emptyMap()
    return runCatching {
        val root = JSONObject(source)
        root.keys().asSequence().associateWith { key ->
            val clip = root.getJSONArray(key)
            require(clip.length() > 0)
            StoryMotion(List(clip.length()) { i ->
                val row = clip.getJSONArray(i)
                val poses = row.getJSONArray(0)
                StoryFrame(List(poses.length()) { j ->
                    val p = poses.getJSONArray(j)
                    StoryPose(p.getString(0),p.getInt(1).toFloat(),p.getInt(2).toFloat(),p.getInt(3).toFloat(),
                              p.optInt(4, 1).toFloat(), p.optInt(5, 0).toFloat())
                },row.optString(1).takeIf { it.isNotEmpty() },row.optInt(2)/100f)
            })
        }
    }.getOrDefault(emptyMap())
}

@Composable
internal fun BoxScope.StoryActors(model: BoardModel, i: Int, art: Map<String, Painter?>, frame: StoryFrame,
                                  finished: Boolean, replay: () -> Unit) {
    Canvas(Modifier.fillMaxSize()) {
        val unit = minOf(size.width/520f, size.height/360f)
        for (p in frame.poses) {
            val sprite = art[p.asset] ?: continue
            val h = p.height * unit
            val w = h * sprite.intrinsicSize.width / sprite.intrinsicSize.height
            val x = size.width*.5f + (p.x-320f)*unit
            val y = size.height + (p.y-360f)*unit
            if (p.y >= 318f) drawOval(Color(0x46391E0A),Offset(x-w*.40f,y-9*unit),Size(w*.80f,12*unit))
            withTransform({
                translate(x,y)
                rotate(p.tilt, Offset.Zero)
                scale(p.facing, 1f, Offset.Zero)
                translate(-w/2,-h)
            }) { with(sprite) { draw(Size(w,h)) } }
        }
        if (frame.flash > 0f) drawRect(Color(0xFFFFE6A7),alpha=frame.flash)
    }
    val actors = model.panels[i].characters
    val cast = if (usesStagedCast(model.level.epoch, model.level.id)) {
        // The palette is shuffled. Order the touch targets by stage position,
        // falling back to the authored cast during a shared pose or cutaway.
        val positions = frame.poses.associate { it.asset to it.x }
        val panelCast = model.level.solution?.getOrNull(i)?.characters.orEmpty()
        if (actors.all { "char_$it" in positions }) actors.sortedBy { positions["char_$it"] }
        else actors.sortedBy { panelCast.indexOf(it) }
    } else actors.sortedBy { model.level.characters.indexOf(it) }
    Row(Modifier.align(Alignment.BottomCenter).fillMaxHeight(.72f).fillMaxWidth(.83f)) {
        for (id in cast) Box(Modifier.weight(1f).fillMaxHeight().clickable {
            if (model.selected != null) model.applySelection(i) else model.removeChar(i,id)
        })
    }
    if (finished) Box(Modifier.align(Alignment.BottomEnd).padding(5.dp).size(26.dp)
        .background(Palette.paper.copy(.95f),CircleShape).clickable(onClick=replay),
        contentAlignment=Alignment.Center) { Text("↻",color=Palette.ink,fontSize=17.sp) }
}
