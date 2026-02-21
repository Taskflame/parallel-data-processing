package app.core;

import java.util.concurrent.BlockingQueue;

public final class Producer {
    private Producer() {}

    public static void produceFakeTasks(BlockingQueue<Task> queue, int tasksCount, int consumersCount) throws InterruptedException {
        for (int i=0; i < tasksCount; i++) {
            int taskId = i; // локальная компия, чтобы лямбда запомниал это занчение
            // put() блокирует producer, если очередь заполнена
            queue.put(() -> {
                try{
                    Thread.sleep(50); // нужен для имитации перегрузки очереди и выполнения параллельных процессов
                } catch (InterruptedException e) {
                    Thread.currentThread().interrupt();
                }
                System.out.println("task " + taskId + " done");
            });

        }
        // кладём poison pill по одной на каждого consumer
        for(int i=0; i<consumersCount; i++) {
            queue.put(new PoisonPill());
        }
    }
}
