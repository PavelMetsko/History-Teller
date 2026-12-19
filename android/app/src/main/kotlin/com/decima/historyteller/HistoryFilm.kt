package com.decima.historyteller

import android.widget.VideoView
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import java.io.File
import kotlinx.coroutines.delay

@Composable
internal fun HistoryFilm(file: File, id: String, finish: () -> Unit) {
    val lastShot = remember(id) { (0..15).lastOrNull { L10n.opt("level.$id.shot$it") != null } ?: 2 }
    var video by remember { mutableStateOf<VideoView?>(null) }
    var shot by remember { mutableIntStateOf(0) }
    var paused by remember { mutableStateOf(false) }
    DisposableEffect(Unit) { onDispose { video?.stopPlayback() } }
    LaunchedEffect(video) {
        while (video != null) {
            shot = ((video?.currentPosition ?: 0) / 4800).coerceIn(0, lastShot)
            delay(100)
        }
    }
    BackHandler(onBack = finish)
    // Keep playback in the board's inset-aware window. A separate dialog on MIUI
    // can report the full display width despite being offset by the cutout.
    Box(Modifier.fillMaxSize().background(Color.Black).clickable(
        interactionSource = remember { MutableInteractionSource() }, indication = null
    ) {}) {
        Box(Modifier.fillMaxSize().background(Color.Black)
            .padding(horizontal = 8.dp, vertical = 4.dp), contentAlignment = Alignment.Center) {
            AndroidView(modifier = Modifier.aspectRatio(16f / 9f), factory = { ctx ->
                VideoView(ctx).apply {
                    video = this
                    setOnErrorListener { _, _, _ -> finish(); true }
                    setOnCompletionListener { finish() }
                    setOnPreparedListener { player ->
                        if (!Settings(ctx).sfx) player.setVolume(0f, 0f)
                        if (!paused) start()
                    }
                    setVideoPath(file.absolutePath)
                }
            })
            Row(Modifier.align(Alignment.TopCenter).fillMaxWidth(.94f).background(Color.Black.copy(.78f)),
                verticalAlignment = Alignment.CenterVertically) {
                Text(L10n.s("level.$id.shot$shot"), color = Color.White, fontSize = 15.sp,
                    lineHeight = 18.sp, textAlign = TextAlign.Center,
                    modifier = Modifier.weight(1f).padding(horizontal = 10.dp, vertical = 6.dp))
                TextButton(onClick = {
                    paused = !paused
                    if (paused) video?.pause() else video?.start()
                }) { Text(if (paused) "▶" else "Ⅱ", color = Color.White) }
                TextButton(onClick = finish) { Text(L10n.s("ui.next") + " ›", color = Color.White) }
            }
        }
    }
}
