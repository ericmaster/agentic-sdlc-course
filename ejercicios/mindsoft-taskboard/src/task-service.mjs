export const LANES = ['planned', 'in_progress', 'for_review', 'done'];

export class TaskBoardError extends Error {
  constructor(code, message) {
    super(message);
    this.name = 'TaskBoardError';
    this.code = code;
  }
}

export class TaskBoard {
  constructor() {
    this.items = new Map();
    this.nextId = 1;
  }

  createWorkPackage({ title, assignee = null }) {
    if (!title || typeof title !== 'string' || !title.trim()) {
      throw new TaskBoardError('INVALID_TITLE', 'El título del WorkPackage es obligatorio');
    }
    const id = `WP${String(this.nextId++).padStart(2, '0')}`;
    const item = {
      id,
      title: title.trim(),
      assignee: assignee ? String(assignee).trim() : null,
      lane: 'planned',
      reopenCount: 0,
      reviewNotes: [],
    };
    this.items.set(id, item);
    return { ...item };
  }

  moveLane(id, targetLane) {
    if (!LANES.includes(targetLane)) {
      throw new TaskBoardError('INVALID_LANE', `Carril inválido: ${targetLane}`);
    }
    const item = this.items.get(id);
    if (!item) {
      throw new TaskBoardError('NOT_FOUND', `No existe ${id}`);
    }
    if (item.lane === 'done') {
      throw new TaskBoardError('ALREADY_DONE', `${id} ya está finalizado`);
    }
    item.lane = targetLane;
    return { ...item };
  }

  reopenWorkPackage(id, reason) {
    const item = this.items.get(id);
    if (!item) {
      throw new TaskBoardError('NOT_FOUND', `No existe ${id}`);
    }
    if (item.lane === 'done') {
      throw new TaskBoardError('ALREADY_DONE', `${id} ya está finalizado`);
    }
    item.lane = 'in_progress';
    const note = reason ? String(reason).trim() : '';
    if (item.reopenCount === 0) {
      item.reviewNotes = note ? [note] : [];
    } else if (note) {
      item.reviewNotes.push(note);
    }
    return { ...item };
  }

  listByLane(lane) {
    if (!LANES.includes(lane)) {
      throw new TaskBoardError('INVALID_LANE', `Carril inválido: ${lane}`);
    }
    return [...this.items.values()]
      .filter((item) => item.lane === lane)
      .map((item) => ({ ...item }));
  }
}
