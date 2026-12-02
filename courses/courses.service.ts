import { Injectable, ForbiddenException, NotFoundException } from "@nestjs/common";
import { PrismaService } from "../prisma/prisma.service";
import { CreateCourseDto } from "./dto/create-course.dto";

@Injectable()
export class CoursesService {
  constructor(private prisma: PrismaService) {}

  async findAll() {
    return this.prisma.course.findMany({
      where: { published: true },
      include: {
        category: true,
        skills: { include: { skill: true } },
        _count: { select: { enrollments: true, ratings: true } }
      },
      orderBy: { createdAt: "desc" }
    });
  }

  async findOne(id: string) {
    const course = await this.prisma.course.findFirst({
      where: { id, published: true },
      include: {
        category: true,
        lessons: { orderBy: { order: "asc" } },
        skills: { include: { skill: true } },
        ratings: true
      }
    });

    if (!course) throw new NotFoundException("Course not found");
    return course;
  }

  async create(dto: CreateCourseDto, user: any) {
    if (!["INSTRUCTOR", "ADMIN"].includes(user.role)) {
      throw new ForbiddenException("Only instructors can create courses");
    }

    const slug = dto.title.toLowerCase()
      .trim()
      .replace(/[^a-z0-9]+/g, "-")
      .replace(/^-|-$/g, "") + "-" + Date.now();

    return this.prisma.course.create({
      data: {
        title: dto.title,
        slug,
        description: dto.description,
        subtitle: dto.subtitle,
        level: dto.level,
        tags: dto.tags || [],
        published: dto.published ?? false,
        categoryId: dto.categoryId,
        authorId: user.userId
      }
    });
  }
}
