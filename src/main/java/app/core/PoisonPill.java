package app.core;
// PoisonPill — это маркер “остановись”
public final class PoisonPill implements Task {
    @Override
    public void run() {
    // нужны для правильного завершения работы команд. по одному poison pill на каждого consumer
    }
}
