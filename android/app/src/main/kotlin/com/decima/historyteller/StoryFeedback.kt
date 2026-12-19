package com.decima.historyteller

import teller.engine.Panel

internal data class StoryIssue(val index: Int, val key: String, val argument: String? = null)

internal fun isStoryChapter(epoch: String?, levelId: String? = null) =
    epoch == "rome_redesign" || epoch == "vietnam_redesign" ||
        (epoch == "rome" && levelId?.startsWith("rr_") == true) ||
        (epoch == "vietnam" && levelId?.startsWith("vr_") == true) ||
        (epoch == "usa" && levelId?.startsWith("us_") == true) ||
        (epoch == "tudor" && levelId?.startsWith("gb_") == true) ||
        (epoch == "poland" && levelId?.startsWith("pl_") == true) ||
        (epoch == "revolution" && levelId?.startsWith("fr_") == true) ||
        (epoch == "empire" && levelId?.startsWith("ru_") == true) ||
        (epoch == "borgia" && levelId?.startsWith("it_") == true) ||
        (epoch == "byzantium" && levelId?.startsWith("bz_") == true)

internal fun usesStagedCast(epoch: String?, id: String) =
    epoch != "rome_redesign" && epoch != "rome" && isStoryChapter(epoch, id)

// Only use in story puzzles with one canonical solution. A missing actor,
// an empty cell or a waiting animation is never evidence of a wrong choice.
internal fun placementIssue(
    id: String, panels: List<Panel>, reference: List<Panel>?, solved: Boolean, i: Int
): StoryIssue? {
    if (solved || reference == null || reference.size != panels.size) return null
    val here = panels.getOrNull(i) ?: return null
    val scene = here.sceneId ?: return null
    val expected = reference[i]
    if (scene != expected.sceneId) {
        val dest = reference.indexOfFirst { it.sceneId == scene }
        if (dest < 0) return StoryIssue(i, "level.$id.place$i")
        if (panels[dest].sceneId == scene) return StoryIssue(i, "ui.story.repeatScene")
        return StoryIssue(i, "ui.story.moveFrame", (dest + 1).toString())
    }
    val extra = here.characters.firstOrNull { it !in expected.characters }
    return extra?.let { StoryIssue(i, "ui.story.removeActor", it) }
}

// Story beats have a fixed chronology. A complete beat in another
// position still needs a hint. Preserve the displaced panel on a swap.
internal fun storyHintIndex(board: List<Panel>, solution: List<Panel>): Int? {
    if (board.size != solution.size) return null
    return board.indices.firstOrNull { i ->
        board[i].sceneId != solution[i].sceneId ||
            board[i].characters.toSet() != solution[i].characters.toSet()
    }
}

internal fun applyStoryHint(board: List<Panel>, solution: List<Panel>, index: Int): List<Panel> {
    val target = solution[index]
    val next = board.toMutableList()
    if (board[index].sceneId != target.sceneId) {
        val src = board.indices.firstOrNull { k ->
            board[k].sceneId == target.sceneId && solution[k].sceneId != target.sceneId
        }
        if (src != null) next[src] = board[index]
    }
    next[index] = Panel(target.sceneId, target.characters.toMutableList())
    return next
}
