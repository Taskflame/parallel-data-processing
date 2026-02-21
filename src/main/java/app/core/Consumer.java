package app.core;

import java.util.concurrent.BlockingQueue;

public final class Consumer implements Runnable {
    private final int id;
    private final BlockingQueue<Task> queue;

    public Consumer(int id, BlockingQueue<Task> queue) {
        this.id = id;
        this.queue = queue;
    }

    @Override
    public void run() {
        try{
            while (true) {
                // берём задачу; take() блокирует поток, если очередь пустая
                Task task = queue.take();

                // если это сигнал оставноки poison pill - выходим из цикла
                if (task instanceof PoisonPill) { // instanceof - проверяет, является ли объект экземпляром заданного класса
                    System.out.println("[consumer " + id + "] stop");
                    break;
                }

                task.run();
            }
        } catch (InterruptedException e) {
          // если поток прервали - коректо восстанавливем флаг прерывания
            Thread.currentThread().interrupt();
        }
    }
}
