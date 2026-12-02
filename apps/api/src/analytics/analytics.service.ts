import { Injectable } from "@nestjs/common";
import { PrismaService } from "../prisma/prisma.service";

@Injectable()
export class AnalyticsService {
  constructor(private prisma: PrismaService) {}

  async getMyAnalytics(userId: string) {
    const [
      totalEnrollments,
      completedCourses,
      totalInteractions,
      completedLessons
    ] = await Promise.all([
      this.prisma.enrollment.count({ where: { userId } }),
      this.prisma.enrollment.count({
        where: { userId, status: "COMPLETED" }
      }),
      this.prisma.interaction.count({ where: { userId } }),
      this.prisma.progress.count({
        where: { completed: true, enrollment: { userId } }
      })
    ]);

    return {
      totalEnrollments,
      completedCourses,
      totalInteractions,
      completedLessons,
      completionRate: totalEnrollments
        ? Math.round((completedCourses / totalEnrollments) * 100)
        : 0
    };
  }
}
